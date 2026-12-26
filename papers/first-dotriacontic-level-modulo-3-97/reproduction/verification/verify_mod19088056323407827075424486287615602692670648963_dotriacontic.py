#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The First Dotriacontic Level Modulo 3^97:
  Activation of Q_3(sigma)^32 in Three Period-27 Clusters,
  Four New v_3 = 3 Entries in Q_81(sigma)^31 (55/58),
  and Frozen Triple Closure Under the B_20 Engine

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1).
"""
import math
import sys

MOD_Y = 3 ** 97
MOD_D = 3 ** 94
MOD_PREV = 3 ** 96
MOD_B20 = 3 ** 102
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
    d = (105 // r_start) + 1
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
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
        mutate = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print(
            "usage: verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py [--mutate {1,2,3}]",
            file=sys.stderr,
        )
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 19088056323407827075424486287615602692670648963, "MOD_Y_exact", counts)
    check(MOD_D == 706965049015104706497203195837614914543357369, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 87..98
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        87: 6639070954125386585294723016055297263324862206,
        88: 11399043677832481602748457382177327266365985781,
        89: 6395657747948718160972640708572112978619261795,
        90: 3438817645826558695801210606913830571976330906,
        91: 12707914955135709292097874730118115007100349744,
        92: 209471125634105098221393539507441456160994776,
        93: 4006135277752260003484151443079817849079025091,
        94: 1413930098030209412994406391675229829086714738,
        95: 2827860196060418825988812783350459658173429476,
        96: 4241790294090628238983219175025689487260144214,
        97: 6362685441135942358474828762538534230890216321,
        98: 0,
    }
    exp_q = {
        87: 122945758409729381209161537334357356728238189,
        88: 564575925948894605151350808699869073315493236,
        89: 471920630951047134007354203633105845764627977,
        90: 63681808256047383255577974202107973555117239,
        91: 235331758428439060964775457965150277909265736,
        92: 3879094919150094411507287768656323262240644,
        93: 427670214836297908868678476494359639662031001,
        94: 26183890704263137277674192438430182020124347,
        95: 52367781408526274555348384876860364040248694,
        96: 78551672112789411833022577315290546060373041,
        97: 471310032676736470998135463891743276362238246,
        98: 0,
    }
    if mutate == 1:
        exp_T[97] = 0
    for k in range(87, 99):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..34 mod 3^94
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 287756298427460444354677218794729893135793214, "c_28", counts)
    check(c[29] == 38024708219816974848602302324853341607642856, "c_29", counts)
    check(c[30] == 311620625171724251057752117415391302066665068, "c_30", counts)
    check(c[31] == 87279635680877124258913974794767273400414490, "c_31", counts)
    check(c[32] == 235655016338368235499067731945871638181119123, "c_32", counts)
    check(c[33] == 0 and c[34] == 0, "c_33_34_zero", counts)
    check((c[28] // (3 ** 81)) % 243 == 128, "c_28_u243", counts)
    check((c[29] // (3 ** 84)) % 243 == 17, "c_29_u243", counts)
    check((c[30] // (3 ** 87)) % 243 == 235, "c_30_u243", counts)
    check(v3(c[31]) == 90 and (c[31] // (3 ** 90)) % 81 == 10, "c_31_unit", counts)
    exact_u31_243 = (catalan(30) * pow(2 ** 30, -1, 243)) % 243
    check(exact_u31_243 == 172, "c_31_exact_u243", counts)
    exact_u32 = (-catalan(31) * pow(2 ** 31, -1, 81)) % 81
    check(v3(c[32]) == 93 and (c[32] // (3 ** 93)) % 3 == 1 and exact_u32 % 27 == 13 and exact_u32 == 67, "c_32_unit", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p32 = poly_pow_dict(Q_dict, 32, 3)
    exp_p32 = [
        (64, 1), (65, 1), (66, 2), (67, 1), (69, 1), (71, 1), (72, 1), (73, 1), (74, 2),
        (91, 2), (92, 2), (93, 1), (94, 2), (96, 2), (98, 2), (99, 2), (100, 2), (101, 1),
        (118, 2), (119, 2),
    ]
    if mutate == 2:
        exp_p32 = exp_p32[:-1]
    check(sorted(p32.items()) == exp_p32, "Q3_32_entries_20", counts)
    check(len(p32) == 20 and min(p32) == 64 and max(p32) == 119, "Q3_32_span", counts)
    check(tuple(sum(1 for k in p32 if k % 3 == r) for r in (0, 1, 2)) == (6, 7, 7), "Q3_32_split", counts)

    p31 = poly_pow_dict(Q_dict, 31, 81)
    p31_prev = poly_pow_dict(Q_dict, 31, 27)
    new31 = sorted((k, v) for k, v in p31.items() if k not in p31_prev)
    check(new31 == [(83, 54), (84, 54), (101, 27), (102, 27)], "Q81_31_new_4_entries", counts)
    check(len(p31) == 55 and min(p31) == 62 and max(p31) == 119, "Q81_31_span", counts)
    check(tuple(sum(1 for k in p31 if k % 3 == r) for r in (0, 1, 2)) == (19, 17, 19), "Q81_31_split", counts)
    check(tuple(sum(1 for v in p31.values() if v3(v) == e) for e in range(4)) == (22, 18, 11, 4), "Q81_31_v3", counts)
    check([k for k in range(62, 120) if k not in p31] == [80, 85, 103], "Q81_31_gaps_3", counts)

    p30 = poly_pow_dict(Q_dict, 30, 2187)
    p30_prev = poly_pow_dict(Q_dict, 30, 729)
    check(sorted((k, v) for k, v in p30.items() if k not in p30_prev) == [], "Q2187_30_zero_new", counts)
    check(len(p30) == 60 and min(p30) == 60 and max(p30) == 119, "Q2187_30_full_60", counts)
    check(tuple(sum(1 for k in p30 if k % 3 == r) for r in (0, 1, 2)) == (20, 20, 20), "Q2187_30_balanced_20", counts)

    p29 = poly_pow_dict(Q_dict, 29, 59049)
    p29_prev = poly_pow_dict(Q_dict, 29, 19683)
    check(sorted((k, v) for k, v in p29.items() if k not in p29_prev) == [], "Q59049_29_zero_new", counts)
    check(len(p29) == 62 and min(p29) == 58 and max(p29) == 119, "Q59049_29_full_62", counts)
    check(tuple(sum(1 for k in p29 if k % 3 == r) for r in (0, 1, 2)) == (20, 21, 21), "Q59049_29_split", counts)

    p28 = poly_pow_dict(Q_dict, 28, 1594323)
    p28_prev = poly_pow_dict(Q_dict, 28, 531441)
    check(sorted((k, v) for k, v in p28.items() if k not in p28_prev) == [], "Q1594323_28_zero_new", counts)
    check(len(p28) == 64 and min(p28) == 56 and max(p28) == 119, "Q1594323_28_full_64", counts)
    check(tuple(sum(1 for k in p28 if k % 3 == r) for r in (0, 1, 2)) == (21, 21, 22), "Q1594323_28_split", counts)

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

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        A[k] = (54 * q[k]) % MOD_Y
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y
    check(sum(((y[k] - gamma[k]) % MOD_Y) % 27 for k in range(N_SERIES)) == 0, "diff_divisible_by_27", counts)
    d_exact = [((y[k] - gamma[k]) % MOD_Y) // 27 for k in range(N_SERIES)]

    d_full = d_exact
    expected_trunc = {
        32: (0, None, None, {}),
        31: (32, (64, 119), (12, 9, 11), {93: 32}),
        30: (55, (62, 119), (19, 18, 18), {90: 24, 91: 18, 92: 10, 93: 3}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    for m_max, (cnt, spn, spl, vc) in expected_trunc.items():
        d_sub = build_d(m_max)
        diff = [(d_full[k] - d_sub[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k, v in enumerate(diff) if v != 0]
        check(len(nz) == cnt, f"trunc_m{m_max}_cnt", counts)
        if cnt > 0:
            check((min(nz), max(nz)) == spn, f"trunc_m{m_max}_span", counts)
            check(tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2)) == spl, f"trunc_m{m_max}_split", counts)
            got_vc = {e: sum(1 for k in nz if v3(diff[k]) == e) for e in range(80, 95) if sum(1 for k in nz if v3(diff[k]) == e)}
            check(got_vc == vc, f"trunc_m{m_max}_v3", counts)

    # 6. Locked B_20 engine confirmation
    B20, P0_20, F20 = lift_block_polys(12, 20, MOD_B20)
    s1_20 = (B20 * F20[1]) % MOD_B20
    d20 = (s1_20 - B20 * B20 * F20[2]) % MOD_B20
    if mutate == 3:
        d20 = (d20 + 1) % MOD_B20
    check(P0_20 % MOD_Y == 2332171819473590375109178065731430339648207281, "B20_P0_mod3p97", counts)
    check(s1_20 % MOD_Y == 13912860752120254388978919863828248765550796852, "B20_S1_mod3p97", counts)
    check(d20 % MOD_Y == 0 and v3(d20) == 99 and (d20 // (3 ** 99)) % 3 == 2, "B20_defect_zero_mod3p97", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
