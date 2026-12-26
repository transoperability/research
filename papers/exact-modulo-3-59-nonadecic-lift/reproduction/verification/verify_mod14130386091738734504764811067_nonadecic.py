#!/usr/bin/env python3
"""Read-only exact verifier for MOD14130386091738734504764811067-NONADECIC (3^59).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI usage:
  verify_mod14130386091738734504764811067_nonadecic.py
  verify_mod14130386091738734504764811067_nonadecic.py --mutate {1,2,3}
  verify_mod14130386091738734504764811067_nonadecic.py --negative
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 59          # 14,130,386,091,738,734,504,764,811,067
MOD_D = 3 ** 56          # 523,347,633,027,360,537,213,511,521
MOD_PREV = 3 ** 58       # 4,710,128,697,246,244,834,921,603,689
MOD_CHK = 3 ** 62        # 381,520,424,476,945,831,628,649,898,809
MOD_B12_CHK = 3 ** 61
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 13              # 1,594,323 (certified mod 3^62; B=3^12 breaks at 3^61)
B12 = 3 ** 12            # 531,441 (prior block size)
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


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 2 and argv[1] == "--negative":
        return 1
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    sys.stderr.write(
        "Usage: verify_mod14130386091738734504764811067_nonadecic.py "
        "[--mutate {1,2,3} | --negative]\n"
    )
    sys.exit(2)


def main():
    mutate = parse_args(sys.argv)

    check("MOD_Y", MOD_Y, 14130386091738734504764811067)
    check("MOD_D", MOD_D, 523347633027360537213511521)
    check("MOD_PREV", MOD_PREV, 4710128697246244834921603689)
    check("MOD_CHK", MOD_CHK, 381520424476945831628649898809)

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
        53: 5143021183824431945950063836,
        54: 4845811416920004974199180750,
        55: 2733037639142882805448337943,
        56: 10292503449538090565199059913,
        57: 12036995559629292355910764983,
        58: 3140085798164163223281069126,
        59: 4710128697246244834921603689,
        60: 0,
        61: 0,
    }
    expected_q = {
        53: 95241133033785776776853034,
        54: 89737248461481573596281125,
        55: 312285624645955876115058315,
        56: 452275732245867130925256870,
        57: 484581141692000497419918075,
        58: 58149737003040059690390169,
        59: 348898422018240358142341014,
        60: 0,
        61: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 23):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    # Exact rational 3-adic unit of c_19 (modulo 3^56 alone fixes the unit only mod 3)
    f19 = Fraction(3 ** 54 * catalan(18), 2 ** 18)
    num19 = f19.numerator
    v19 = 0
    while num19 % 3 == 0:
        num19 //= 3
        v19 += 1
    u19_81 = (num19 * pow(f19.denominator, -1, 81)) % 81
    if mutate == 1:
        u19_81 = (u19_81 + 27) % 81

    check("v3_C18", v3(catalan(18)), 1)
    check("v3_C19", v3(catalan(19)), 1)
    check("v3_C20", v3(catalan(20)), 1)
    check("v3_C21", v3(catalan(21)), 1)
    check("c16_mod_D", cm[16], 415769290131018478911125319)
    check("c17_mod_D", cm[17], 63175022916883027811781912)
    check("c18_mod_D", cm[18], 12922163778453346597864482)
    check("c19_mod_D", cm[19], 348898422018240358142341014)
    check("c19_v3_exact", v19, 55)
    check("c19_u3_exact", u19_81 % 3, 2)
    check("c19_u9_exact", u19_81 % 9, 2)
    check("c19_u27_exact", u19_81 % 27, 2)
    check("c19_u81_exact", u19_81, 56)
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
    expected_mm_oct = [
        38, 39, 42, 44, 47, 48, 51, 53, 56, 57, 60, 62, 65,
        66, 69, 71, 74, 75, 78, 80, 92, 93, 96, 98, 119,
    ]
    check("nonadecic_mismatches", len(mm_non), 0)
    check("octadecic_only_mismatches", len(mm_oct), 25)
    check("octadecic_only_first", mm_oct[0], 38)
    check("octadecic_only_indices", mm_oct, expected_mm_oct)
    check("mm_oct_split", (sum(k % 3 == 0 for k in mm_oct), sum(k % 3 == 1 for k in mm_oct), sum(k % 3 == 2 for k in mm_oct)), (12, 0, 13))

    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_sq = poly_mul_dict(Q3, Q3, 3)
    check("Q3_sq_terms", sorted(Q3_sq.items()), [(4, 1), (5, 1), (6, 2), (7, 2), (8, 1)])
    Q3_19 = poly_pow_dict(Q3, 19, 3)
    terms3 = sorted((k, v) for k, v in Q3_19.items() if k < N_SERIES)
    expected_Q3_19 = [
        (38, 1), (39, 2), (40, 2), (47, 1), (48, 2), (49, 2),
        (56, 2), (57, 1), (58, 1), (65, 2), (66, 1), (67, 1),
        (74, 1), (75, 2), (76, 2),
    ]
    if mutate == 2:
        terms3 = terms3[:-1]
    check("Q3_19_terms", terms3, expected_Q3_19)
    check("Q3_19_count", len(terms3), 15)
    check("Q3_19_max_shift", max(k for k, _ in terms3), 76)
    check("Q3_19_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (5, 5, 5))
    check("Q3_19_res_counts", {r: sum(v == r for _, v in terms3) for r in (1, 2)}, {1: 7, 2: 8})

    # Prior block size B = 3^12: explicit quadratic-shift defect check mod 3^61
    P0_12 = 1
    S1_12 = 0
    S2_12 = 0
    for j in range(1, B12):
        if j % 3 == 0:
            continue
        P0_12 = (P0_12 * j) % MOD_B12_CHK
        ij = pow(j, -1, MOD_B12_CHK)
        S1_12 = (S1_12 + ij) % MOD_B12_CHK
        S2_12 = (S2_12 + ij * ij) % MOD_B12_CHK
    e2_12 = ((S1_12 * S1_12 - S2_12) * pow(2, -1, MOD_B12_CHK)) % MOD_B12_CHK
    PB12_quad = (P0_12 * (1 + B12 * S1_12 + B12 * B12 * e2_12)) % MOD_B12_CHK
    PB12_direct = 1
    for j in range(1, B12):
        if j % 3 == 0:
            continue
        PB12_direct = (PB12_direct * (B12 + j)) % MOD_B12_CHK
    b12_defect = (PB12_direct - PB12_quad) % MOD_B12_CHK
    if mutate == 3:
        b12_defect = 0
    check("B12_defect_mod_3p61", b12_defect, 2 * (3 ** 60))

    # Block size B = 3^13: exact quadratic shift certified mod 3^62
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
    check("B13_P0_mod_3p59", P0 % MOD_Y, 6397095241543078276052394563)
    check("B13_BS1_mod_3p59", (B * S1) % MOD_Y, 8614735811706467520084477951)
    check("B13_B2e2_mod_3p59", (B * B * e2) % MOD_Y, 8614735811706467520084477951)
    check("B13_BS1_minus_B2e2_mod_3p61", (B * S1 - B * B * e2) % (3 ** 61), 0)
    check("B13_PB_direct_vs_quad_mod_3p62", PB_direct, PB_quad)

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
            if val < 67:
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
    for m in range(1, 20):
        vv = v3(cm[m])
        m_sub = 3 ** (56 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 60) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 76)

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

    check("y_366", eval_yk_fast(366), 7307394288759652933257249123)
    check("y_367", eval_yk_fast(367), 863456712429800991095124255)
    check("y_368", eval_yk_fast(368), 4494259576235653088373842067)

    expected_tower = {
        31: (3772978689836493884966107833, 11359445933598674081111193942),
        32: (2811450022229252849866487568, 8312820474420181270960851375),
        33: (5696036025050975955165348363, 3322310760216925196647068009),
        34: (11172664108324541144033577045, 4163453811087958914823607040),
        35: (8873165950242580082193702066, 1640024658474857760293989947),
        36: (1641274332749728762948515936, 9210312116314161223882841226),
        37: (9206563093489548215919263259, 629835834534985337881098456),
        38: (641082903008824361771832357, 12240878588133778491121515699),
        39: (12207137382712261419449313996, 5668522510814868040929886104),
        40: (5769746127079419255946491213, 11255204651032864886739963822),
        41: (10951533802239211241690148495, 8625544322117608854074541735),
        42: (9536556868498569789223987716, 2384139217124642447305996929),
        43: (13781487669720494146622470053, 6977968440364807162846820280),
        44: (1046695266054721074427023042, 7326866862383047520989161294),
        45: (10990300293574571281483741941, 6280171596328326446562138252),
        46: (9420257394492489669843207378, 9420257394492489669843207378),
        47: (0, 0),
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
