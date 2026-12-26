#!/usr/bin/env python3
"""Read-only exact verifier for MOD10301051460877537453973547267843-HENICOSIC (3^65).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 65          # 10,301,051,460,877,537,453,973,547,267,843
MOD_D = 3 ** 62          # 381,520,424,476,945,831,628,649,898,809
MOD_PREV = 3 ** 64       # 3,433,683,820,292,512,484,657,849,089,281
MOD_CHK = 3 ** 68        # 278,128,389,443,693,511,257,285,776,231,761
MOD_CEIL = 3 ** 72       # exact ceiling test modulus for B = 3^14
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 14              # 4,782,969 (upgraded from 3^13; exact mod 3^70, breaks at 2*3^70 mod 3^72)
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


def main():
    check("MOD_Y", MOD_Y, 10301051460877537453973547267843)
    check("MOD_D", MOD_D, 381520424476945831628649898809)
    check("MOD_PREV", MOD_PREV, 3433683820292512484657849089281)
    check("MOD_CHK", MOD_CHK, 278128389443693511257285776231761)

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
        60: 918475095963017742809712719355,
        61: 7036932273685889783372875911366,
        62: 4069551194420755537372265587296,
        63: 6104326791631133306058398380944,
        64: 3433683820292512484657849089281,
        65: 6867367640585024969315698178562,
        66: 0,
        67: 0,
    }
    expected_q = {
        60: 207769010311862133273764073837,
        61: 130313560623812773766164368729,
        62: 75362059155939917358745659024,
        63: 113043088733909876038118488536,
        64: 254346949651297221085766599206,
        65: 127173474825648610542883299603,
        66: 0,
        67: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 25):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c19_mod_D", cm[19], 108681858458681871561339225861)
    check("c20_mod_D", cm[20], 122463346128402365707961695914)
    check("c21_mod_D", cm[21], 127173474825648610542883299603)
    check("v3_C20", v3(catalan(20)), 1)
    check("v3_C21", v3(catalan(21)), 1)
    check("c21_v3", v3(cm[21]), 61)
    check("c21_u3", (cm[21] // (3 ** 61)) % 3, 1)
    check("c22_mod_D", cm[22], 0)
    check("c23_mod_D", cm[23], 0)
    check("c24_mod_D", cm[24], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_ico = [0] * N_SERIES
    d_hen = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 22):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 20:
                d_ico[k] = (d_ico[k] + add) % MOD_D
            d_hen[k] = (d_hen[k] + add) % MOD_D

    mm_hen = [k for k in range(N_SERIES) if d_hen[k] != d_direct[k]]
    mm_ico = [k for k in range(N_SERIES) if d_ico[k] != d_direct[k]]
    check("henicosic_mismatches", len(mm_hen), 0)
    check("icosic_only_mismatches", len(mm_ico), 54)
    check("icosic_only_first", mm_ico[0], 42)
    check("icosic_only_last", mm_ico[-1], 104)
    check("mm_ico_split", (sum(k % 3 == 0 for k in mm_ico), sum(k % 3 == 1 for k in mm_ico), sum(k % 3 == 2 for k in mm_ico)), (18, 18, 18))

    # Mod-3 support of Q_3(sigma)^21 (Freshman's Dream: in F_3[sigma^3])
    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_21 = poly_pow_dict(Q3, 21, 3)
    terms3 = sorted((k, v) for k, v in Q3_21.items() if k < N_SERIES)
    expected_Q3_21 = [
        (42, 1), (45, 2), (48, 2), (51, 1), (54, 2), (57, 2), (60, 2), (63, 1),
        (66, 1), (69, 2), (72, 1), (75, 1), (78, 1), (81, 2), (84, 2),
    ]
    check("Q3_21_terms", terms3, expected_Q3_21)
    check("Q3_21_count", len(terms3), 15)
    check("Q3_21_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (15, 0, 0))

    # Upgraded block size B = 3^14 & exact quadratic ceiling mod 3^72
    P0 = 1
    S1 = 0
    S2 = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % MOD_CEIL
        ij = pow(j, -1, MOD_CEIL)
        S1 = (S1 + ij) % MOD_CEIL
        S2 = (S2 + ij * ij) % MOD_CEIL
    e2 = ((S1 * S1 - S2) * pow(2, -1, MOD_CEIL)) % MOD_CEIL
    PB_direct = 1
    for j in range(B + 1, 2 * B):
        if j % 3 == 0:
            continue
        PB_direct = (PB_direct * j) % MOD_CEIL
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CEIL

    check("B14_P0_mod_3p65", P0 % MOD_Y, 5176262242580109116953286921480)
    check("B14_BS1_mod_3p65", (B * S1) % MOD_Y, 10152128903316666245387178273711)
    check("B14_B2e2_mod_3p65", (B * B * e2) % MOD_Y, 10152128903316666245387178273711)
    check("B14_quad_balance_mod_3p72", (B * S1 - B * B * e2) % MOD_CEIL, 11 * (3 ** 69))
    check("B14_PB_diff_mod_3p72", (PB_direct - PB_quad) % MOD_CEIL, 2 * (3 ** 70))
    check("B14_PB_eq_mod_3p70", (PB_direct - PB_quad) % (3 ** 70), 0)

    P0y = P0 % MOD_CHK
    BS1y = (B * S1) % MOD_CHK
    B2e2y = (B * B * e2) % MOD_CHK

    def u3_fact_mod_shifted(n, mod):
        res = 1
        p0_m = P0y % mod
        bs1_m = BS1y % mod
        b2e2_m = B2e2y % mod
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
    for m in range(1, 22):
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
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 22):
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

    check("y_366", eval_yk_fast(366), 3370339284122578465067282283069)
    check("y_367", eval_yk_fast(367), 622600444748934119200746811203)
    check("y_368", eval_yk_fast(368), 5501214449262603375441885347130)

    expected_tower = {
        50: (763040848953891663257299797618, 5341285942677241642801098583326),
        51: (8011928914015862464201647874989, 4578245093723349979543798785708),
        52: (6867367640585024969315698178562, 6867367640585024969315698178562),
        53: (0, 0),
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
