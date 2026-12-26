#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Second Dotriacontic Level Modulo 3^98:
  Balanced Surge of Q_9(sigma)^32 to 39/56 (13,13,13),
  Closure of k=80 in Q_243(sigma)^31 (56/58, Two Gaps Left),
  and Frozen Triple Closure Under the B_20 Engine

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} and --negative (alias for --mutate 1, exits 1); unknown args exit 2.
"""
import math
import sys

MOD_Y = 3 ** 98
MOD_D = 3 ** 95
MOD_PREV = 3 ** 97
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


def poly_mul_dict_cap(a, b, mod, cap):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if idx <= cap:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_dict(a, e, mod, cap=N_SERIES - 1):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0 and k <= cap}
    while e > 0:
        if e & 1:
            res = poly_mul_dict_cap(res, base, mod, cap)
        base = poly_mul_dict_cap(base, base, mod, cap)
        e >>= 1
    return res


def sqrt_series_mod(A, N, mod):
    inv2 = pow(2, -1, mod)
    y = [0] * N
    y[0] = 1
    for k in range(1, N):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % mod
        y[k] = ((A[k] - conv) * inv2) % mod
    return y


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
    args = sys.argv[1:]
    if len(args) == 0:
        pass
    elif len(args) == 1 and args[0] == "--negative":
        mutate = 1
    elif len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
        mutate = int(args[1])
    else:
        print(f"usage error: unknown or invalid argument(s): {' '.join(args)}", file=sys.stderr)
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 57264168970223481226273458862846808078011946889, "MOD_Y_exact", counts)
    check(MOD_D == 2120895147045314119491609587512844743630072107, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 88..99
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D
    check(all(T[k] % 27 == 0 for k in range(2, N_SERIES)), "T_div_27_all_k_lt_120", counts)

    exp_T = {
        88: 49575156324648135753597429957408532651707283707,
        89: 44571770394764372311821613283803318363960559721,
        90: 3438817645826558695801210606913830571976330906,
        91: 12707914955135709292097874730118115007100349744,
        92: 38385583772449759249070366114738646841502292702,
        93: 4006135277752260003484151443079817849079025091,
        94: 1413930098030209412994406391675229829086714738,
        95: 2827860196060418825988812783350459658173429476,
        96: 23329846617498455314407705462641292179930793177,
        97: 44538798087951596509323801337769739616231514247,
        98: 19088056323407827075424486287615602692670648963,
        99: 0,
    }
    exp_q = {
        88: 1978506023979104018145757200375098902402207974,
        89: 1885850728981256547001760595308335674851342715,
        90: 63681808256047383255577974202107973555117239,
        91: 235331758428439060964775457965150277909265736,
        92: 710844143934254800908710483606271237805598013,
        93: 1134635263851402615365881672331974554205388370,
        94: 26183890704263137277674192438430182020124347,
        95: 52367781408526274555348384876860364040248694,
        96: 1492481770142998824827428968990520375147087779,
        97: 1885240130706945883992541855566973105448952984,
        98: 1413930098030209412994406391675229829086714738,
        99: 0,
    }
    if mutate == 1:
        exp_T[98] = 0
    for k in range(88, 100):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..34 mod 3^95
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 287756298427460444354677218794729893135793214, "c_28", counts)
    check(c[29] == 38024708219816974848602302324853341607642856, "c_29", counts)
    check(c[30] == 1018585674186828957554955313253006216610022437, "c_30", counts)
    check(c[31] == 1501209733711086537253320366469997102487129228, "c_31", counts)
    check(c[32] == 942620065353472941996270927783486552724476492, "c_32", counts)
    check(c[33] == 0 and c[34] == 0, "c_33_34_zero", counts)
    check(v3(c[28]) == 81 and (c[28] // (3 ** 81)) % 243 == 128, "c_28_v3_u243", counts)
    check(v3(c[29]) == 84 and (c[29] // (3 ** 84)) % 243 == 17, "c_29_v3_u243", counts)
    check(v3(c[30]) == 87 and (c[30] // (3 ** 87)) % 243 == 235, "c_30_v3_u243", counts)
    check(v3(c[31]) == 90 and (c[31] // (3 ** 90)) % 243 == 172, "c_31_v3_u243", counts)
    check(v3(c[32]) == 93 and (c[32] // (3 ** 93)) % 9 == 4, "c_32_unit_mod9", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p32 = poly_pow_dict(Q_dict, 32, 9)
    p32_prev = poly_pow_dict(Q_dict, 32, 3)
    new32 = sorted((k, v) for k, v in p32.items() if k not in p32_prev)
    exp_new32 = [
        (68, 6), (70, 6), (75, 6), (76, 6), (78, 6), (80, 6), (81, 6), (82, 6),
        (83, 3), (95, 3), (97, 3), (102, 6), (109, 6), (110, 6), (111, 3),
        (112, 6), (114, 6), (116, 6), (117, 6),
    ]
    if mutate == 2:
        exp_new32 = exp_new32[:-1]
    check(new32 == exp_new32, "Q9_32_new_19_entries", counts)
    check(len(p32) == 39 and min(p32) == 64 and max(p32) == 119, "Q9_32_span", counts)
    check(tuple(sum(1 for k in p32 if k % 3 == r) for r in (0, 1, 2)) == (13, 13, 13), "Q9_32_balanced_13", counts)
    check(tuple(sum(1 for v in p32.values() if v3(v) == e) for e in range(2)) == (20, 19), "Q9_32_v3", counts)
    check(
        [k for k in range(64, 120) if k not in p32]
        == [77, 79, 84, 85, 86, 87, 88, 89, 90, 103, 104, 105, 106, 107, 108, 113, 115],
        "Q9_32_gaps_17",
        counts,
    )

    p31 = poly_pow_dict(Q_dict, 31, 243)
    p31_prev = poly_pow_dict(Q_dict, 31, 81)
    new31 = sorted((k, v) for k, v in p31.items() if k not in p31_prev)
    check(new31 == [(80, 81)], "Q243_31_new_k80", counts)
    check(len(p31) == 56 and min(p31) == 62 and max(p31) == 119, "Q243_31_span", counts)
    check(tuple(sum(1 for k in p31 if k % 3 == r) for r in (0, 1, 2)) == (19, 17, 20), "Q243_31_split", counts)
    check(tuple(sum(1 for v in p31.values() if v3(v) == e) for e in range(5)) == (22, 18, 11, 4, 1), "Q243_31_v3", counts)
    check([k for k in range(62, 120) if k not in p31] == [85, 103], "Q243_31_gaps_2", counts)

    p30 = poly_pow_dict(Q_dict, 30, 6561)
    p30_prev = poly_pow_dict(Q_dict, 30, 2187)
    check(sorted((k, v) for k, v in p30.items() if k not in p30_prev) == [], "Q6561_30_zero_new", counts)
    check(len(p30) == 60 and min(p30) == 60 and max(p30) == 119, "Q6561_30_full_60", counts)
    check(tuple(sum(1 for k in p30 if k % 3 == r) for r in (0, 1, 2)) == (20, 20, 20), "Q6561_30_balanced_20", counts)

    p29 = poly_pow_dict(Q_dict, 29, 177147)
    p29_prev = poly_pow_dict(Q_dict, 29, 59049)
    check(sorted((k, v) for k, v in p29.items() if k not in p29_prev) == [], "Q177147_29_zero_new", counts)
    check(len(p29) == 62 and min(p29) == 58 and max(p29) == 119, "Q177147_29_full_62", counts)
    check(tuple(sum(1 for k in p29 if k % 3 == r) for r in (0, 1, 2)) == (20, 21, 21), "Q177147_29_split", counts)

    p28 = poly_pow_dict(Q_dict, 28, 4782969)
    p28_prev = poly_pow_dict(Q_dict, 28, 1594323)
    check(sorted((k, v) for k, v in p28.items() if k not in p28_prev) == [], "Q4782969_28_zero_new", counts)
    check(len(p28) == 64 and min(p28) == 56 and max(p28) == 119, "Q4782969_28_full_64", counts)
    check(tuple(sum(1 for k in p28 if k % 3 == r) for r in (0, 1, 2)) == (21, 21, 22), "Q4782969_28_split", counts)
    check(tuple(sum(1 for v in p30.values() if v3(v) == e) for e in range(8)) == (8, 12, 13, 21, 5, 1, 0, 0), "Q6561_30_v3", counts)
    check(tuple(sum(1 for v in p29.values() if v3(v) == e) for e in range(11)) == (15, 13, 25, 8, 0, 1, 0, 0, 0, 0, 0), "Q177147_29_v3", counts)
    check(tuple(sum(1 for v in p28.values() if v3(v) == e) for e in range(14)) == (9, 9, 34, 5, 4, 0, 1, 1, 0, 0, 1, 0, 0, 0), "Q4782969_28_v3", counts)

    # Full support intervals (q_k = 0 mod 3^95 for k >= 99, so deg Q = 98)
    check(all(q[k] == 0 for k in range(99, N_SERIES)), "q_vanishes_k_ge_99", counts)
    p32_full = poly_pow_dict(Q_dict, 32, 9, cap=140)
    p31_full = poly_pow_dict(Q_dict, 31, 243, cap=140)
    p30_full = poly_pow_dict(Q_dict, 30, 6561, cap=140)
    p29_full = poly_pow_dict(Q_dict, 29, 177147, cap=140)
    p28_full = poly_pow_dict(Q_dict, 28, 4782969, cap=140)
    check(len(p32_full) == 49 and min(p32_full) == 64 and max(p32_full) == 129, "Q9_32_full_interval", counts)
    check(len(p31_full) == 65 and min(p31_full) == 62 and max(p31_full) == 128 and [k for k in range(62, 129) if k not in p31_full] == [85, 103], "Q243_31_full_interval", counts)
    check(len(p30_full) == 67 and min(p30_full) == 60 and max(p30_full) == 126, "Q6561_30_full_interval", counts)
    check(len(p29_full) == 69 and min(p29_full) == 58 and max(p29_full) == 126, "Q177147_29_full_interval", counts)
    check(len(p28_full) == 69 and min(p28_full) == 56 and max(p28_full) == 124, "Q4782969_28_full_interval", counts)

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

    # Independent direct square-root extraction: y = sqrt(1 + sigma/2 + 54 Q)
    A_direct = [0] * N_SERIES
    A_direct[0] = 1
    A_direct[1] = INV2
    for k in range(2, N_SERIES):
        A_direct[k] = (54 * q[k]) % MOD_Y
    y_direct = sqrt_series_mod(A_direct, N_SERIES, MOD_Y)
    gamma_direct = pow_gamma_series(1, N_SERIES - 1, MOD_Y)
    diff_y_gamma = [(y_direct[k] - gamma_direct[k]) % MOD_Y for k in range(N_SERIES)]
    check(all(v % 27 == 0 for v in diff_y_gamma), "y_minus_gamma_div_27_all", counts)
    d_direct = [(v // 27) % MOD_D for v in diff_y_gamma]
    d_full = build_d(32)
    check(d_direct == d_full, "d_direct_equals_catalan_m32", counts)
    expected_trunc = {
        32: (0, None, None, {}),
        31: (50, (64, 119), (18, 17, 15), {93: 32, 94: 18}),
        30: (56, (62, 119), (19, 18, 19), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1}),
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
            got_vc = {e: sum(1 for k in nz if v3(diff[k]) == e) for e in range(80, 96) if sum(1 for k in nz if v3(diff[k]) == e)}
            check(got_vc == vc, f"trunc_m{m_max}_v3", counts)

    # 6. Locked B_20 engine confirmation
    B20, P0_20, F20 = lift_block_polys(12, 20, MOD_B20)
    s1_20 = (B20 * F20[1]) % MOD_B20
    d20 = (s1_20 - B20 * B20 * F20[2]) % MOD_B20
    if mutate == 3:
        d20 = (d20 + 1) % MOD_B20
    check(P0_20 % MOD_Y == 40508284466289244525958150640962635724989505207, "B20_P0_mod3p98", counts)
    check(s1_20 % MOD_Y == 33000917075528081464403406151443851458221445815, "B20_S1_mod3p98", counts)
    check(d20 % MOD_Y == 0 and v3(d20) == 99 and (d20 // (3 ** 99)) % 3 == 2, "B20_defect_zero_mod3p98", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
