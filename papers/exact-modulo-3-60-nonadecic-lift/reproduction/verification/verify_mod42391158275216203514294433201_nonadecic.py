#!/usr/bin/env python3
"""Read-only exact verifier for MOD42391158275216203514294433201-NONADECIC (3^60).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 60          # 42,391,158,275,216,203,514,294,433,201
MOD_D = 3 ** 57          # 1,570,042,899,082,081,611,640,534,563
MOD_PREV = 3 ** 59       # 14,130,386,091,738,734,504,764,811,067
MOD_CHK = 3 ** 63        # 1,144,561,273,430,837,494,885,949,696,427
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 13              # 1,594,323 (certified through mod 3^63)
N_SERIES = 120

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})")


def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
    return c


def catalan(j):
    return math.comb(2 * j, j) // (j + 1)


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
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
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
    num = 1
    den = 1
    out[0] = 1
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


def parse_args(argv):
    mutate = 0
    skip_b = False
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            mutate = 1
            i += 1
        elif arg == "--skip-b":
            skip_b = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                print("ERROR: --mutate requires 1, 2, or 3", file=sys.stderr)
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        elif arg.startswith("--mutate="):
            val = arg.split("=", 1)[1]
            if val not in ("1", "2", "3"):
                print("ERROR: --mutate requires 1, 2, or 3", file=sys.stderr)
                sys.exit(2)
            mutate = int(val)
            i += 1
        else:
            print(f"ERROR: unknown argument: {arg}", file=sys.stderr)
            sys.exit(2)
    if skip_b and mutate == 3:
        print("ERROR: --mutate 3 requires the B = 3^13 block (omit --skip-b)", file=sys.stderr)
        sys.exit(2)
    return mutate, skip_b


def main():
    mutate, skip_b = parse_args(sys.argv[1:])
    check("MOD_Y", MOD_Y, 42391158275216203514294433201)
    check("MOD_D", MOD_D, 1570042899082081611640534563)
    check("MOD_PREV", MOD_PREV, 14130386091738734504764811067)
    check("MOD_CHK", MOD_CHK, 1144561273430837494885949696427)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    expected_T = {
        54: 33106583600397473983728802884,
        55: 2733037639142882805448337943,
        56: 38553275633015559574728682047,
        57: 26167381651368026860675576050,
        58: 3140085798164163223281069126,
        59: 4710128697246244834921603689,
        60: 28260772183477469009529622134,
        61: 0,
        62: 0,
    }
    expected_q = {
        54: 613084881488842110809792646,
        55: 835633257673316413328569836,
        56: 1498970998300588205352279912,
        57: 484581141692000497419918075,
        58: 58149737003040059690390169,
        59: 872246055045600895355852535,
        60: 523347633027360537213511521,
        61: 0,
        62: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 23):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c16_mod_D", cm[16], 1462464556185739553338148361)
    check("c17_mod_D", cm[17], 586522655944243565025293433)
    check("c18_mod_D", cm[18], 12922163778453346597864482)
    check("c19_mod_D", cm[19], 348898422018240358142341014 + (1 if mutate == 1 else 0))
    check("c19_v3", v3(cm[19]), 55)
    check("c19_u9", (cm[19] // (3 ** 55)) % 9, 2)
    check("c19_u27", (cm[19] // (3 ** 55)) % 27, 2)
    check("c20_mod_D", cm[20], 0)
    check("c21_mod_D", cm[21], 0)
    check("c22_mod_D", cm[22], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_oct = [0] * N_SERIES
    d_non = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 20):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 18:
                d_oct[k] = (d_oct[k] + add) % MOD_D
            d_non[k] = (d_non[k] + add) % MOD_D

    mm_non = [k for k in range(N_SERIES) if d_non[k] != d_direct[k]]
    mm_oct = [k for k in range(N_SERIES) if d_oct[k] != d_direct[k]]
    v55 = [k for k in mm_oct if v3((d_direct[k] - d_oct[k]) % MOD_D) == 55]
    v56 = [k for k in mm_oct if v3((d_direct[k] - d_oct[k]) % MOD_D) == 56]
    check("nonadecic_mismatches", len(mm_non), 0)
    check("octadecic_only_mismatches", len(mm_oct), 50 - (1 if mutate == 2 else 0))
    check("octadecic_only_first", mm_oct[0], 38)
    check("mm_oct_split", (sum(k % 3 == 0 for k in mm_oct), sum(k % 3 == 1 for k in mm_oct), sum(k % 3 == 2 for k in mm_oct)), (23, 6, 21))
    check("mm_oct_v55_count", len(v55), 25)
    check("mm_oct_v55_split", (sum(k % 3 == 0 for k in v55), sum(k % 3 == 1 for k in v55), sum(k % 3 == 2 for k in v55)), (12, 0, 13))
    check("mm_oct_v56_count", len(v56), 25)
    check("mm_oct_v56_split", (sum(k % 3 == 0 for k in v56), sum(k % 3 == 1 for k in v56), sum(k % 3 == 2 for k in v56)), (11, 6, 8))

    Q9 = {k: q[k] % 9 for k in range(2, N_SERIES) if q[k] % 9 != 0}
    check("Q9_terms", sorted(Q9.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_19 = poly_pow_dict(Q9, 19, 9)
    terms9 = sorted((k, v) for k, v in Q9_19.items() if k < N_SERIES)
    expected_Q9_19 = [
        (38, 1), (39, 2), (40, 2), (42, 6), (43, 6),
        (47, 1), (48, 2), (49, 2), (50, 3), (51, 3),
        (52, 3), (53, 3), (54, 6), (55, 6), (56, 5),
        (57, 1), (58, 1), (60, 3), (61, 3), (62, 6),
        (63, 3), (64, 3), (65, 8), (66, 7), (67, 7),
        (68, 3), (71, 6), (72, 3), (73, 3), (74, 1),
        (75, 2), (76, 2), (77, 6),
    ]
    check("Q9_19_terms", terms9, expected_Q9_19)
    check("Q9_19_count", len(terms9), 33)
    check("Q9_19_max_shift", max(k for k, _ in terms9), 77)
    check("Q9_19_split", (sum(k % 3 == 0 for k, _ in terms9), sum(k % 3 == 1 for k, _ in terms9), sum(k % 3 == 2 for k, _ in terms9)), (11, 11, 11))
    check("Q9_19_units", sum(v % 3 != 0 for _, v in terms9), 15)
    check("Q9_19_mult3", sum(v % 3 == 0 for _, v in terms9), 18)
    check("Q9_19_res_counts", {r: sum(v == r for _, v in terms9) for r in range(1, 9)}, {1: 5, 2: 6, 3: 11, 4: 0, 5: 1, 6: 7, 7: 2, 8: 1})

    if not skip_b:
        # Block size B = 3^13: certified through mod 3^63
        P0 = 1
        S1 = 0
        S2 = 0
        for j in range(1, B):
            if j % 3 == 0:
                continue
            P0 = (P0 * j) % MOD_CHK
            ij = pow(j, -1, MOD_CHK)
            S1 = (S1 + ij) % MOD_CHK
            S2 = (S2 + ij * ij) % MOD_CHK
        e2 = ((S1 * S1 - S2) * pow(2, -1, MOD_CHK)) % MOD_CHK
        PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK
        PB_direct = 1
        for j in range(1, B):
            if j % 3 == 0:
                continue
            PB_direct = (PB_direct * (B + j)) % MOD_CHK
        check("B13_P0_mod_3p60", P0 % MOD_Y, 6397095241543078276052394563)
        check("B13_BS1_mod_3p60", (B * S1) % MOD_Y, 36875507995183936529614100085 + (1 if mutate == 3 else 0))
        check("B13_B2e2_mod_3p60", (B * B * e2) % MOD_Y, 36875507995183936529614100085)
        check("B13_BS1_minus_B2e2_mod_3p63", (B * S1 - B * B * e2) % MOD_CHK, 0)
        check("B13_PB_direct_vs_quad_mod_3p63", PB_direct, PB_quad)

        def u3_fact_mod_shifted(n, mod):
            res = 1
            p0_m = P0 % mod
            bs1_m = (B * S1) % mod
            b2e2_m = (B * B * e2) % mod
            while n > 0:
                qb, rem = divmod(n, B)
                if qb > 0:
                    s_r = (qb * (qb - 1) // 2) % mod
                    s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                    shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                    res = (res * pow(p0_m, qb, mod) * shift) % mod
                if rem > 0:
                    for j in range(1, rem + 1):
                        if j % 3 != 0:
                            res = (res * (qb * B + j)) % mod
                n //= 3
            return res

        def v3_fact(n):
            c = 0
            while n > 0:
                n //= 3
                c += n
            return c

        def comb_window_mod(lo, hi, mod_w):
            u_2lo = u3_fact_mod_shifted(2 * lo, mod_w)
            u_lo = u3_fact_mod_shifted(lo, mod_w)
            v_2lo = v3_fact(2 * lo)
            v_lo = v3_fact(lo)
            cw = {}
            for x in range(lo, hi + 1):
                if x > lo:
                    for val in (2 * x - 1, 2 * x):
                        vv = v3(val)
                        v_2lo += vv
                        u_2lo = (u_2lo * (val // (3 ** vv))) % mod_w
                    vv = v3(x)
                    v_lo += vv
                    u_lo = (u_lo * (x // (3 ** vv))) % mod_w
                vc = v_2lo - 2 * v_lo
                uc = (u_2lo * pow((u_lo * u_lo) % mod_w, -1, mod_w)) % mod_w
                cw[x] = (uc * pow(3, vc, mod_w)) % mod_w
            return cw

        q_polys = {}
        max_shift = 0
        for m in range(1, 20):
            vm = v3(cm[m])
            m_sub = MOD_D // (3 ** vm)
            qm = {k: q[k] % m_sub for k in range(2, N_SERIES) if q[k] % m_sub != 0}
            qp = poly_pow_dict(qm, m, m_sub)
            qp = {k: v for k, v in qp.items() if k < N_SERIES and v != 0}
            q_polys[m] = (m_sub, qp)
            if qp:
                ms = max(qp.keys())
                if ms > max_shift:
                    max_shift = ms

        def eval_yk_fast(k):
            lo = max(0, k - max_shift)
            d0 = 2 * k - 1
            vd0 = v3(d0)
            extra = max(3, vd0)
            mod_w = MOD_Y * (3 ** extra)
            cw = comb_window_mod(lo, k, mod_w)
            du0 = d0 // (3 ** vd0)
            gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
            if (k - 1) % 2 == 1:
                gk = (-gk) % MOD_Y
            yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
            dk = 0
            for m in range(1, 20):
                m_sub, qp = q_polys[m]
                r = m - 1
                den = 1
                for j in range(1, r + 1):
                    den *= 2 * j - 1
                vden = v3(den)
                inv_den_u = pow(den // (3 ** vden), -1, m_sub)
                m_hi = m_sub * (3 ** vden)
                tm = 0
                for idx, coeff in qp.items():
                    x = k - idx
                    if x < 0:
                        continue
                    c_hi = cw[x] % m_hi
                    prod_num = 1
                    for j in range(1, r + 1):
                        prod_num = (prod_num * (2 * x + 2 * j - 1)) % m_hi
                    total = (c_hi * prod_num) % m_hi
                    total = ((total // (3 ** vden)) * inv_den_u) % m_sub
                    if x % 2 == 1:
                        total = (-total) % m_sub
                    gx = (total * pow(8, -x, m_sub)) % m_sub
                    tm = (tm + coeff * gx) % m_sub
                dk = (dk + cm[m] * tm) % MOD_D
            return (yk + 27 * dk) % MOD_Y

        for kt in (70, 85, 119):
            check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

        check("y_366", eval_yk_fast(366), 21437780380498387438022060190)
        check("y_367", eval_yk_fast(367), 29124228895907270000624746389)
        check("y_368", eval_yk_fast(368), 32755031759713122097903464201)

        expected_tower = {
            31: (17903364781575228389730918900, 11359445933598674081111193942),
            32: (31072222205706721859396109702, 8312820474420181270960851375),
            33: (33956808208528444964694970497, 17452696851955659701411879076),
            34: (25303050200063275648798388112, 32424225994565427924353229174),
            35: (8873165950242580082193702066, 29900796841952326769823612081),
            36: (15771660424488463267713327003, 37471084299791630233412463360),
            37: (37467335276967017225448885393, 14760221926273719842645909523),
            38: (14771468994747558866536643424, 40501650771611247500651137833),
            39: (40467909566189730428978936130, 5668522510814868040929886104),
            40: (5769746127079419255946491213, 25385590742771599391504774889),
            41: (25081919893977945746454959562, 8625544322117608854074541735),
            42: (9536556868498569789223987716, 16514525308863376952070807996),
            43: (13781487669720494146622470053, 35238740623842276172376442414),
            44: (1046695266054721074427023042, 21457252954121782025753972361),
            45: (39251072477052040291013364075, 20410557688067060951326949319),
            46: (9420257394492489669843207378, 23550643486231224174608018445),
            47: (14130386091738734504764811067, 14130386091738734504764811067),
            48: (0, 0),
        }
        for m, (e1, e2_val) in expected_tower.items():
            k1 = (3 ** (m + 11) + 1) // 2 + 12395
            k2 = (3 ** (m + 12) + 1) // 2 + 71444
            check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
            check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)


    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
