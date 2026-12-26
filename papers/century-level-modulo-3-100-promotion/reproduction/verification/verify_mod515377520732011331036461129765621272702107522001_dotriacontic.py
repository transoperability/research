#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Century Level Modulo 3^100:
  Promotion to the B_21 Engine (v_3 = 104),
  Quadruple Full Closure via Q_2187(sigma)^31 (58/58),
  and Stalled Q_81(sigma)^32 Layer (53/56)

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} and --negative (alias for --mutate 1) for adversarial negative controls (exits 1); exits 2 on invalid arguments.
"""
import math
import sys

MOD_Y = 3 ** 100
MOD_D = 3 ** 97
MOD_PREV = 3 ** 99
MOD_B21 = 3 ** 106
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
    args = sys.argv[1:]
    if len(args) == 0:
        pass
    elif args == ["--negative"]:
        mutate = 1
    elif len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
        mutate = int(args[1])
    else:
        print(f"ERROR: invalid arguments: {args}", file=sys.stderr)
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 515377520732011331036461129765621272702107522001, "MOD_Y_exact", counts)
    check(MOD_D == 19088056323407827075424486287615602692670648963, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 90..101
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    # Verify exact divisibility of T[k] by 27 on 2 <= k <= 120
    check(all(T[k] % 27 == 0 for k in range(2, N_SERIES + 1)), "T_div27_2_to_120", counts)

    exp_T = {
        90: 117967155586273521148348128332607446728000224684,
        91: 470821266716923559102285545632892579631195924856,
        92: 95649752742673240475343824977585454919514239591,
        93: 404855318069316628587398363483007474395162653314,
        94: 1413930098030209412994406391675229829086714738,
        95: 346412874017401306183629565960431308126245110810,
        96: 137858184557945417766954623188334908335954686955,
        97: 502652149849739446319511472240544204240327089359,
        98: 477201408085195676885612157190390067316766224075,
        99: 57264168970223481226273458862846808078011946889,
        100: 343585013821340887357640753177080848468071681334,
        101: 0,
    }
    exp_q = {
        90: 2184576955301361502747187561714952717185189346,
        91: 8718912346609695538931213808016529252429554164,
        92: 11315319879160825398366758421170494955955958548,
        93: 7497320704987344973840710434870508785095604691,
        94: 26183890704263137277674192438430182020124347,
        95: 6415053222544468633030177147415394594930465015,
        96: 12096957505369569422285476906554744093297448314,
        97: 18852401307069458839925418555669731054489529840,
        98: 18381091274392722368927283091777987778127291594,
        99: 10604475735226570597458047937564223718150360535,
        100: 6362685441135942358474828762538534230890216321,
        101: 0,
    }
    if mutate == 1:
        exp_T[100] = 0
    for k in range(90, 102):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..35 mod 3^97
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 10892232033654031041812725156358953611286153749, "c_28", counts)
    check(c[29] == 14884290737537015811289869414914766547018147605, "c_29", counts)
    check(c[30] == 9502166262368085435521393663304385191130310865, "c_30", counts)
    check(c[31] == 18468370910073599493186197066572755051527706084, "c_31", counts)
    check(c[32] == 15788886094670671778437538040373399758134981241, "c_32", counts)
    check(c[33] == 0 and c[34] == 0 and c[35] == 0, "c_33_35_zero", counts)
    check(v3(c[32]) == 93 and (c[32] // (3 ** 93)) % 81 == 67, "c_32_unit_mod81", counts)
    # Exact valuation of c_33 prior to reduction mod 3^97: 3*(33-1) + v3(C_32) = 96 + 1 = 97
    c33_exact_num = ((-1) ** 32) * (3 ** 96) * catalan(32)
    check(v3(c33_exact_num) == 97, "c_33_exact_v3_97", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p32 = poly_pow_dict(Q_dict, 32, 81)
    p32_prev = poly_pow_dict(Q_dict, 32, 27)
    check(sorted((k, v) for k, v in p32.items() if k not in p32_prev) == [], "Q81_32_zero_new", counts)
    check(len(p32) == 53 and min(p32) == 64 and max(p32) == 119, "Q81_32_span", counts)
    check(tuple(sum(1 for k in p32 if k % 3 == r) for r in (0, 1, 2)) == (16, 19, 18), "Q81_32_split", counts)
    check(tuple(sum(1 for v in p32.values() if v3(v) == e) for e in range(4)) == (20, 19, 14, 0), "Q81_32_v3", counts)
    check([k for k in range(64, 120) if k not in p32] == [87, 105, 113], "Q81_32_gaps_3", counts)

    p31 = poly_pow_dict(Q_dict, 31, 2187)
    p31_prev = poly_pow_dict(Q_dict, 31, 729)
    new31 = sorted((k, v) for k, v in p31.items() if k not in p31_prev)
    exp_new31 = [(103, 1458)]
    if mutate == 2:
        exp_new31 = []
    check(new31 == exp_new31, "Q2187_31_new_k103", counts)
    check(len(p31) == 58 and min(p31) == 62 and max(p31) == 119, "Q2187_31_full_58", counts)
    check(tuple(sum(1 for k in p31 if k % 3 == r) for r in (0, 1, 2)) == (19, 19, 20), "Q2187_31_split", counts)
    check(tuple(sum(1 for v in p31.values() if v3(v) == e) for e in range(7)) == (22, 18, 11, 4, 1, 1, 1), "Q2187_31_v3", counts)
    check([k for k in range(62, 120) if k not in p31] == [], "Q2187_31_zero_gaps", counts)

    p30 = poly_pow_dict(Q_dict, 30, 59049)
    p30_prev = poly_pow_dict(Q_dict, 30, 19683)
    check(sorted((k, v) for k, v in p30.items() if k not in p30_prev) == [], "Q59049_30_zero_new", counts)
    check(len(p30) == 60 and min(p30) == 60 and max(p30) == 119, "Q59049_30_full_60", counts)
    check(tuple(sum(1 for k in p30 if k % 3 == r) for r in (0, 1, 2)) == (20, 20, 20), "Q59049_30_balanced_20", counts)

    p29 = poly_pow_dict(Q_dict, 29, 1594323)
    p29_prev = poly_pow_dict(Q_dict, 29, 531441)
    check(sorted((k, v) for k, v in p29.items() if k not in p29_prev) == [], "Q1594323_29_zero_new", counts)
    check(len(p29) == 62 and min(p29) == 58 and max(p29) == 119, "Q1594323_29_full_62", counts)
    check(tuple(sum(1 for k in p29 if k % 3 == r) for r in (0, 1, 2)) == (20, 21, 21), "Q1594323_29_split", counts)

    p28 = poly_pow_dict(Q_dict, 28, 43046721)
    p28_prev = poly_pow_dict(Q_dict, 28, 14348907)
    check(sorted((k, v) for k, v in p28.items() if k not in p28_prev) == [], "Q43046721_28_zero_new", counts)
    check(len(p28) == 64 and min(p28) == 56 and max(p28) == 119, "Q43046721_28_full_64", counts)
    check(tuple(sum(1 for k in p28 if k % 3 == r) for r in (0, 1, 2)) == (21, 21, 22), "Q43046721_28_split", counts)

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

    # Direct square-root recurrence for y(sigma) = (1 + sigma/2 + sum_{k>=2} T_k sigma^k)^{1/2} mod 3^100
    A = [0] * N_SERIES
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES):
        A[k] = T[k]
    y_direct = [0] * N_SERIES
    y_direct[0] = 1
    for k in range(1, N_SERIES):
        conv = sum(y_direct[i] * y_direct[k - i] for i in range(1, k)) % MOD_Y
        y_direct[k] = ((A[k] - conv) * INV2) % MOD_Y
    # Cross-check y_direct^2 == A mod 3^100
    y_sq = poly_mul(y_direct, y_direct, N_SERIES - 1, MOD_Y)
    check(y_sq[:N_SERIES] == A[:N_SERIES], "y_direct_sq_eq_A", counts)

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    y_minus_gamma = [(y_direct[k] - gamma[k]) % MOD_Y for k in range(N_SERIES)]
    check(all(v % 27 == 0 for v in y_minus_gamma), "y_minus_gamma_div27", counts)
    d_direct = [(v // 27) % MOD_D for v in y_minus_gamma]

    expected_trunc = {
        32: (0, None, None, {}),
        31: (55, (64, 119), (18, 19, 18), {93: 32, 94: 18, 95: 3, 96: 2}),
        30: (58, (62, 119), (19, 19, 20), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1, 95: 1, 96: 1}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    for m_max, (cnt, spn, spl, vc) in expected_trunc.items():
        d_sub = build_d(m_max)
        diff = [(d_direct[k] - d_sub[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k, v in enumerate(diff) if v != 0]
        check(len(nz) == cnt, f"trunc_m{m_max}_cnt", counts)
        if cnt > 0:
            check((min(nz), max(nz)) == spn, f"trunc_m{m_max}_span", counts)
            check(tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2)) == spl, f"trunc_m{m_max}_split", counts)
            got_vc = {e: sum(1 for k in nz if v3(diff[k]) == e) for e in range(80, 98) if sum(1 for k in nz if v3(diff[k]) == e)}
            check(got_vc == vc, f"trunc_m{m_max}_v3", counts)

    # 6a. Preceding B_20 = 3^20 harmonic block defect check (nonzero mod 3^100)
    B20, P0_20, F20 = lift_block_polys(12, 20, MOD_B21)
    s1_20 = (B20 * F20[1]) % MOD_B21
    d20 = (s1_20 - B20 * B20 * F20[2]) % MOD_B21
    check(B20 == 3486784401, "B20_exact", counts)
    check(d20 % MOD_Y == 2 * (3 ** 99) and v3(d20) == 99 and (d20 // (3 ** 99)) % 3 == 2, "B20_defect_2_3p99", counts)

    # 6b. Promoted B_21 = 3^21 engine verification
    B21, P0_21, F21 = lift_block_polys(12, 21, MOD_B21)
    s1_21 = (B21 * F21[1]) % MOD_B21
    d21 = (s1_21 - B21 * B21 * F21[2]) % MOD_B21
    if mutate == 3:
        d21 = (d21 + 1) % MOD_B21
    check(B21 == 10460353203, "B21_exact", counts)
    check(P0_21 % MOD_Y == 358439433210886747439939547185792080081310206961, "B21_P0_mod3p100", counts)
    check(s1_21 % MOD_Y == 375647240307246868502430836323362716669871515004, "B21_S1_mod3p100", counts)
    check(d21 % MOD_Y == 0 and v3(d21) == 104 and (d21 // (3 ** 104)) % 3 == 2, "B21_defect_v3_104", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
