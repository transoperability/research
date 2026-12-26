#!/usr/bin/env python3
"""Read-only exact verifier for MOD8862938119652501095929-TETRADECIC (3^46).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 46          # 8,862,938,119,652,501,095,929
MOD_D = 3 ** 43          # 328,256,967,394,537,077,627
MOD_PREV = 3 ** 45       # 2,954,312,706,550,833,698,643
MOD_CHK = 3 ** 48
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10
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
    P[0] = 20 % mod
    R = [0] * (N + 1)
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


def main():
    check("MOD_Y", MOD_Y, 8862938119652501095929)
    check("MOD_D", MOD_D, 328256967394537077627)
    check("MOD_PREV", MOD_PREV, 2954312706550833698643)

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
        39: 3737806702801169110263,
        40: 6285513042332432190117,
        41: 6297670707791489118918,
        42: 3319042670322541562673,
        43: 5142692489181080882823,
        44: 7549910250074352785421,
        45: 3939083608734444931524,
        46: 0,
        47: 0,
        48: 0,
    }
    expected_q = {
        39: 233347126341734633448,
        40: 280526873370091357149,
        41: 116623531625768317017,
        42: 225592236851389678863,
        43: 259363529793214481088,
        44: 303941636476423220025,
        45: 72945992754341572806,
        46: 0,
        47: 0,
        48: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 18):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C13", v3(catalan(13)), 0)
    check("v3_C14", v3(catalan(14)), 2)
    check("c12_mod_D", cm[12], 320724440326854343962)
    check("c13_mod_D", cm[13], 107317664237354371515)
    check("c14_mod_D", cm[14], 101313878825474406675)
    check("c14_v3", v3(cm[14]), 39)
    check("c14_u81", (cm[14] // (3 ** 39)) % 81, 25)
    check("c15_mod_D", cm[15], 0)
    check("c16_mod_D", cm[16], 0)
    check("c17_mod_D", cm[17], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_tridec = [0] * N_SERIES
    d_tetradec = [0] * N_SERIES
    term14 = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 15):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m == 14:
                term14[k] = add
            if m <= 13:
                d_tridec[k] = (d_tridec[k] + add) % MOD_D
            d_tetradec[k] = (d_tetradec[k] + add) % MOD_D

    mm_tet = [k for k in range(N_SERIES) if d_tetradec[k] != d_direct[k]]
    mm_tri = [k for k in range(N_SERIES) if d_tridec[k] != d_direct[k]]
    check("tetradecic_mismatches", len(mm_tet), 0)
    check("tridecic_only_mismatches", len(mm_tri), 90)
    check("tridecic_only_first", mm_tri[0], 28)
    check("mm_tri_r0", sum(k % 3 == 0 for k in mm_tri), 30)
    check("mm_tri_r1", sum(k % 3 == 1 for k in mm_tri), 30)
    check("mm_tri_r2", sum(k % 3 == 2 for k in mm_tri), 30)

    v3_39 = [k for k in mm_tri if v3(term14[k]) == 39]
    v3_40 = [k for k in mm_tri if v3(term14[k]) == 40]
    v3_41 = [k for k in mm_tri if v3(term14[k]) == 41]
    v3_42 = [k for k in mm_tri if v3(term14[k]) == 42]
    check("v3_39_split", (len(v3_39), sum(k % 3 == 0 for k in v3_39), sum(k % 3 == 1 for k in v3_39), sum(k % 3 == 2 for k in v3_39)), (47, 21, 13, 13))
    check("v3_40_split", (len(v3_40), sum(k % 3 == 0 for k in v3_40), sum(k % 3 == 1 for k in v3_40), sum(k % 3 == 2 for k in v3_40)), (29, 9, 10, 10))
    check("v3_41_split", (len(v3_41), sum(k % 3 == 0 for k in v3_41), sum(k % 3 == 1 for k in v3_41), sum(k % 3 == 2 for k in v3_41)), (11, 0, 5, 6))
    check("v3_42_split", (len(v3_42), sum(k % 3 == 0 for k in v3_42), sum(k % 3 == 1 for k in v3_42), sum(k % 3 == 2 for k in v3_42)), (3, 0, 2, 1))

    Q81 = {k: q[k] % 81 for k in range(2, N_SERIES) if q[k] % 81 != 0}
    check("Q81_terms", sorted(Q81.items()), [(2, 10), (3, 47), (4, 47), (5, 51), (6, 54)])
    Q81_14 = poly_pow_dict(Q81, 14, 81)
    terms81 = sorted((k, v) for k, v in Q81_14.items() if k < N_SERIES)
    expected_Q81_14 = [
        (28, 46), (29, 46), (30, 50), (31, 79), (32, 21), (33, 79), (34, 39),
        (35, 58), (36, 13), (37, 18), (38, 1), (39, 16), (40, 65), (41, 42),
        (42, 56), (43, 18), (44, 80), (45, 2), (46, 34), (47, 39), (48, 34),
        (49, 44), (50, 45), (51, 20), (52, 54), (53, 35), (54, 20), (55, 5),
        (56, 55), (57, 24), (58, 36), (59, 27),
    ]
    check("Q81_14_terms", terms81, expected_Q81_14)
    check("Q81_14_count", len(terms81), 32)
    check("Q81_14_max_shift", max(k for k, _ in terms81), 59)
    check("Q81_14_units", sum(1 for _, v in terms81 if v % 3 != 0), 21)
    check("Q81_14_mult3_only", [k for k, v in terms81 if v % 3 == 0 and v % 9 != 0], [32, 34, 41, 47, 57])
    check("Q81_14_mult9_only", [k for k, v in terms81 if v % 9 == 0 and v % 27 != 0], [37, 43, 50, 58])
    check("Q81_14_mult27", [k for k, v in terms81 if v % 27 == 0], [52, 59])
    check("Q81_14_missing", [s for s in range(28, 60) if s not in dict(terms81)], [])
    check("Q81_14_r0", sum(k % 3 == 0 for k, _ in terms81), 10)
    check("Q81_14_r1", sum(k % 3 == 1 for k, _ in terms81), 11)
    check("Q81_14_r2", sum(k % 3 == 2 for k, _ in terms81), 11)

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

    check("P0_mod_3p46", P0 % MOD_Y, 6423945746901345119537)
    check("BS1_mod_3p46", (B * S1) % MOD_Y, 3389954390061410638476)
    check("B2e2_mod_3p46", (B * B * e2) % MOD_Y, 3389954390061410638476)
    check("BS1_minus_B2e2_mod_3p48", (B * S1 - B * B * e2) % MOD_CHK, 0)
    check("PB_direct_vs_quad_mod_3p48", PB_direct, PB_quad)

    for n, exp_val in ((2, 39366), (3, 9565938), (4, 2324522934)):
        bn = 3 ** n
        mn = 3 ** (5 * n)
        sn = 0
        en = 0
        for j in range(1, bn):
            if j % 3 == 0:
                continue
            ij = pow(j, -1, mn)
            en = (en + sn * ij) % mn
            sn = (sn + ij) % mn
        check(f"obs_discrep_n{n}", (bn * sn - bn * bn * en) % mn, exp_val)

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
                base = qb * B
                for j in range(1, rem + 1):
                    if j % 3 != 0:
                        res = (res * (base + j)) % mod
            n //= 3
        return res

    def comb_window_mod(lo, hi, mod):
        def u3_and_v3(n):
            v = 0
            t = n // 3
            while t > 0:
                v += t
                t //= 3
            return v, u3_fact_mod_shifted(n, mod)

        vn, un = u3_and_v3(2 * lo)
        vd, ud = u3_and_v3(lo)
        out = {}
        for x in range(lo, hi + 1):
            val = vn - 2 * vd
            if val < 52:
                u = (un * pow((ud * ud) % mod, -1, mod)) % mod
                out[x] = (u * pow(3, val, mod)) % mod
            else:
                out[x] = 0
            if x < hi:
                for t in (2 * x + 1, 2 * x + 2):
                    w = t
                    while w % 3 == 0:
                        vn += 1
                        w //= 3
                    un = (un * w) % mod
                w = x + 1
                while w % 3 == 0:
                    vd += 1
                    w //= 3
                ud = (ud * w) % mod
        return out

    q_polys = {}
    max_shift = 0
    for m in range(1, 15):
        vv = v3(cm[m])
        m_sub = 3 ** (43 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 48) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 59)

    def eval_yk_fast(k):
        lo = k - max_shift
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
        for m in range(1, 15):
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

    for kt in (60, 80, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 8164363601609676939771)
    check("y_367", eval_yk_fast(367), 2691998895376826433288)
    check("y_368", eval_yk_fast(368), 5462769784222645781031)

    expected_tower = {
        29: (2881366713796492125837, 7367545268188498853406),
        30: (218837978263024718418, 4486178554392006727569),
        31: (8206424184863426940675, 4267340576128982009151),
        32: (1969541804367222465762, 4923854510918056164405),
        33: (2954312706550833698643, 2954312706550833698643),
        34: (0, 0),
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
