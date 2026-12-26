#!/usr/bin/env python3
"""Read-only exact verifier for MOD127173474825648610542883299603-NONADECIC (3^61).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 61          # 127,173,474,825,648,610,542,883,299,603
MOD_D = 3 ** 58          # 4,710,128,697,246,244,834,921,603,689
MOD_PREV = 3 ** 60       # 42,391,158,275,216,203,514,294,433,201
MOD_CHK = 3 ** 64        # 3,433,683,820,292,512,484,657,849,089,281
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 13              # 1,594,323 (certified through mod 3^64)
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
    usage = f"usage: {argv[0]} [--mutate {{1,2,3}}]"
    args = argv[1:]
    if not args:
        return None
    if len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
        return int(args[1])
    print(usage, file=sys.stderr)
    sys.exit(2)


def main():
    mutate = parse_args(sys.argv)
    check("MOD_Y", MOD_Y, 127173474825648610542883299603)
    check("MOD_D", MOD_D, 4710128697246244834921603689)
    check("MOD_PREV", MOD_PREV, 42391158275216203514294433201)
    check("MOD_CHK", MOD_CHK, 3433683820292512484657849089281)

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
        55: 87515354189575289834037204345,
        56: 38553275633015559574728682047,
        57: 26167381651368026860675576050,
        58: 45531244073380366737575502327,
        59: 4710128697246244834921603689,
        60: 28260772183477469009529622134,
        61: 42391158275216203514294433201,
        62: 0,
        63: 0,
    }
    expected_q = {
        55: 3975719055837479636609638962,
        56: 3069013897382669816992814475,
        57: 484581141692000497419918075,
        58: 3198235535167203282971459295,
        59: 2442288954127682506996387098,
        60: 523347633027360537213511521,
        61: 3140085798164163223281069126,
        62: 0,
        63: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 23):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c16_mod_D", cm[16], 3032507455267821164978682924)
    check("c17_mod_D", cm[17], 586522655944243565025293433)
    check("c18_mod_D", cm[18], 1582965062860534958238399045)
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
    v57 = [k for k in mm_oct if v3((d_direct[k] - d_oct[k]) % MOD_D) == 57]
    check("nonadecic_mismatches", len(mm_non), 0)
    check("octadecic_only_mismatches", len(mm_oct), 65 if mutate == 2 else 66)
    check("octadecic_only_first", mm_oct[0], 38)
    check("mm_oct_split", (sum(k % 3 == 0 for k in mm_oct), sum(k % 3 == 1 for k in mm_oct), sum(k % 3 == 2 for k in mm_oct)), (24, 16, 26))
    check("mm_oct_v55_count", len(v55), 25)
    check("mm_oct_v55_split", (sum(k % 3 == 0 for k in v55), sum(k % 3 == 1 for k in v55), sum(k % 3 == 2 for k in v55)), (12, 0, 13))
    check("mm_oct_v56_count", len(v56), 25)
    check("mm_oct_v56_split", (sum(k % 3 == 0 for k in v56), sum(k % 3 == 1 for k in v56), sum(k % 3 == 2 for k in v56)), (11, 6, 8))
    check("mm_oct_v57_count", len(v57), 16)
    check("mm_oct_v57_split", (sum(k % 3 == 0 for k in v57), sum(k % 3 == 1 for k in v57), sum(k % 3 == 2 for k in v57)), (1, 10, 5))

    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_terms", sorted(Q27.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_19 = poly_pow_dict(Q27, 19, 27)
    terms27 = sorted((k, v) for k, v in Q27_19.items() if k < N_SERIES)
    expected_Q27_19 = [
        (38, 10), (39, 2), (40, 11), (41, 18), (42, 15),
        (43, 6), (44, 18), (45, 18), (47, 10), (48, 20),
        (49, 2), (50, 3), (51, 21), (52, 21), (53, 21),
        (54, 15), (55, 6), (56, 23), (57, 1), (58, 10),
        (59, 9), (60, 12), (61, 3), (62, 6), (63, 21),
        (64, 12), (65, 8), (66, 7), (67, 7), (68, 3),
        (69, 18), (71, 24), (72, 12), (73, 12), (74, 1),
        (75, 2), (76, 20), (77, 24),
    ]
    check("Q27_19_terms", terms27, expected_Q27_19)
    check("Q27_19_count", len(terms27), 38)
    check("Q27_19_max_shift", max(k for k, _ in terms27), 77)
    check("Q27_19_no_terms_ge_78", [k for k, v in Q27_19.items() if k >= 78 and v != 0], [])
    check("Q27_19_split", (sum(k % 3 == 0 for k, _ in terms27), sum(k % 3 == 1 for k, _ in terms27), sum(k % 3 == 2 for k, _ in terms27)), (13, 11, 14))
    t27_v0 = [(k, v) for k, v in terms27 if v3(v) == 0]
    t27_v1 = [(k, v) for k, v in terms27 if v3(v) == 1]
    t27_v2 = [(k, v) for k, v in terms27 if v3(v) == 2]
    check("Q27_19_v0", (len(t27_v0), (sum(k % 3 == 0 for k, _ in t27_v0), sum(k % 3 == 1 for k, _ in t27_v0), sum(k % 3 == 2 for k, _ in t27_v0))), (15, (5, 5, 5)))
    check("Q27_19_v1", (len(t27_v1), (sum(k % 3 == 0 for k, _ in t27_v1), sum(k % 3 == 1 for k, _ in t27_v1), sum(k % 3 == 2 for k, _ in t27_v1))), (18, (6, 6, 6)))
    check("Q27_19_v2", (len(t27_v2), (sum(k % 3 == 0 for k, _ in t27_v2), sum(k % 3 == 1 for k, _ in t27_v2), sum(k % 3 == 2 for k, _ in t27_v2))), (5, (2, 0, 3)))
    missing_int = [k for k in range(38, 78) if k not in dict(terms27)]
    check("Q27_19_missing", missing_int, [46, 70])

    # Block size B = 3^13: certified through mod 3^64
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
    PB_direct = 1
    for j in range(B + 1, 2 * B):
        if j % 3 == 0:
            continue
        PB_direct = (PB_direct * j) % MOD_CHK
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK

    check("B13_P0_mod_3p61", P0 % MOD_Y, 6397095241543078276052394563)
    check("B13_BS1_mod_3p61", (B * S1) % MOD_Y, 121657824545616343558202966487 + (1 if mutate == 3 else 0))
    check("B13_B2e2_mod_3p61", (B * B * e2) % MOD_Y, 121657824545616343558202966487)
    check("B13_quad_balance_mod_3p64", (B * S1 - B * B * e2) % MOD_CHK, 0)
    check("B13_PB_direct_eq_quad_mod_3p64", PB_direct, PB_quad)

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

    check("y_366", eval_yk_fast(366), 63828938655714590952316493391)
    check("y_367", eval_yk_fast(367), 113906545446339677029213612791)
    check("y_368", eval_yk_fast(368), 32755031759713122097903464201)

    expected_tower = {
        44: (85829011816487128103015889444, 21457252954121782025753972361),
        45: (124033389027484447319602230477, 62801715963283264465621382520),
        46: (9420257394492489669843207378, 65941801761447427688902451646),
        47: (98912702642171141533353677469, 56521544366954938019059244268),
        48: (84782316550432407028588866402, 84782316550432407028588866402),
        49: (0, 0),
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
