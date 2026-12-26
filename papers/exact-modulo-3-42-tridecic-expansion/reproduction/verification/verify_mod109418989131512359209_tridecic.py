#!/usr/bin/env python3
"""Read-only exact verifier for MOD109418989131512359209-TRIDECIC (3^42).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 42          # 109,418,989,131,512,359,209
MOD_D = 3 ** 39          # 4,052,555,153,018,976,267
MOD_PREV = 3 ** 41       # 36,472,996,377,170,786,403
MOD_CHK = 3 ** 44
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


def hensel_residuals_ok(N, mod):
    c3 = [0] * (N + 1); c3[0] = (-20) % mod; c3[1] = 4 % mod
    c2 = [0] * (N + 1); c2[0] = 4 % mod; c2[1] = 16 % mod; c2[2] = 2 % mod
    c1 = [0] * (N + 1); c1[2] = (-4) % mod; c1[3] = (-4) % mod
    c0 = [0] * (N + 1); c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1); r0 = [0] * (N + 1)
    P = [0] * (N + 1); P[0] = 20 % mod
    R = [0] * (N + 1); R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1); rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]
    p0P = poly_mul(p0, P, N, mod)
    p0R = poly_mul(p0, R, N, mod)
    r0P = poly_mul(r0, P, N, mod)
    r0R = poly_mul(r0, R, N, mod)
    rho2 = poly_mul(rho, rho, N, mod)
    fourS_minus_P = [(4 * S[k] - P[k]) % mod for k in range(N + 1)]
    lhs_S = poly_mul(fourS_minus_P, fourS_minus_P, N, mod)
    return (
        [(p0[k] - P[k]) % mod for k in range(N + 1)] == c3,
        [(r0[k] + R[k] - p0P[k]) % mod for k in range(N + 1)] == c2,
        [(p0R[k] - r0P[k]) % mod for k in range(N + 1)] == c1,
        r0R == c0,
        rho2 == R,
        lhs_S == [(4 * R[k]) % mod for k in range(N + 1)],
    )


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


def poly_pow(a, e, N, mod):
    res = [0] * (N + 1)
    res[0] = 1
    base = [x % mod for x in a]
    while e > 0:
        if e & 1:
            res = poly_mul(res, base, N, mod)
        base = poly_mul(base, base, N, mod)
        e >>= 1
    return res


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


def parse_cli(argv):
    if not argv:
        return 0
    if len(argv) == 2 and argv[0] in ("--mutate", "--negative") and argv[1] in ("1", "2", "3"):
        return int(argv[1])
    sys.stderr.write("Usage: verify_mod109418989131512359209_tridecic.py [--mutate {1,2,3} | --negative {1,2,3}]\n")
    sys.exit(2)


def main():
    mutate = parse_cli(sys.argv[1:])
    check("MOD_Y", MOD_Y, 109418989131512359209)
    r3, r2, r1, r0_ok, rho_ok, s_ok = hensel_residuals_ok(N_SERIES, MOD_Y)
    check("quartic_res_c3", r3, True)
    check("quartic_res_c2", r2, True)
    check("quartic_res_c1", r1, True)
    check("quartic_res_c0", r0_ok, True)
    check("rho_sq_eq_R", rho_ok, True)
    check("fourS_minus_P_sq", s_ok, True)
    check("MOD_D", MOD_D, 4052555153018976267)
    check("MOD_PREV", MOD_PREV, 36472996377170786403)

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
        36: 36823217192863784352,
        37: 72495708848450575443,
        38: 72945992754341572806,
        39: 17561072329748897157,
        40: 48630661836227715204,
        41: 60788327295284644005,
        42: 36472996377170786403,
        43: 0,
        44: 0,
    }
    expected_q = {
        36: 681911429497477488,
        37: 3368790703332646938,
        38: 1350851717672992089,
        39: 2351482619652986229,
        40: 900567811781994726,
        41: 3151987341236981541,
        42: 2701703435345984178,
        43: 0,
        44: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 17):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C12", v3(catalan(12)), 0)
    check("c12_mod_D", cm[12], 572583238355218869)
    check("c13_mod_D", cm[13], 1951230258860988573)
    check("c13_u27", (cm[13] // (3 ** 36)) % 27, 14 if mutate == 1 else 13)
    check("c14_mod_D", cm[14], 0)
    check("c15_mod_D", cm[15], 0)
    check("c16_mod_D", cm[16], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y
    gam = pow_gamma_series(1, N_SERIES, MOD_Y)
    check("div_by_27_all", all(((y[k] - gam[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)), True)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N_SERIES + 1)]

    d_dodec = [0] * (N_SERIES + 1)
    d_tridec = [0] * (N_SERIES + 1)
    t13_mod27 = [0] * (N_SERIES + 1)
    for m in range(1, 14):
        vv = v3(cm[m])
        m_sub = 3 ** (39 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_SERIES, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_SERIES, m_sub)
        term = poly_mul(qpow, gm, N_SERIES, m_sub)
        if m == 13:
            t13_mod27 = [x % 27 for x in term]
        for k in range(N_SERIES + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 12:
                d_dodec[k] = (d_dodec[k] + add) % MOD_D
            d_tridec[k] = (d_tridec[k] + add) % MOD_D

    mm_tri = [k for k in range(N_SERIES) if d_tridec[k] != d_direct[k]]
    mm_dod = [k for k in range(N_SERIES) if d_dodec[k] != d_direct[k]]
    check("tridecic_mismatches", len(mm_tri), 0)
    check("dodecic_only_mismatches", len(mm_dod), 86 if mutate == 2 else 85)
    check("dodecic_only_first", mm_dod[0], 26)
    expected_layers = {0: (22, 9, 0), 1: (0, 14, 11), 2: (13, 8, 8)}
    for r, (e0, e1, e2_val) in expected_layers.items():
        ks = [k for k in mm_dod if k % 3 == r]
        check(f"mm_r{r}_l0", len([k for k in ks if v3(t13_mod27[k]) == 0]), e0)
        check(f"mm_r{r}_l1", len([k for k in ks if v3(t13_mod27[k]) == 1]), e1)
        check(f"mm_r{r}_l2", len([k for k in ks if v3(t13_mod27[k]) == 2]), e2_val)

    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_terms", sorted(Q27.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_13 = poly_pow_dict(Q27, 13, 27)
    terms27 = sorted((k, v) for k, v in Q27_13.items() if k < N_SERIES)
    expected_Q27_13 = [
        (26, 10), (27, 17), (28, 5), (29, 2), (30, 4), (31, 19), (32, 26), (33, 25), (34, 13),
        (35, 20), (36, 1), (37, 4), (38, 16), (39, 5), (40, 8), (41, 13), (42, 8), (43, 20),
        (44, 8), (45, 7), (46, 1), (47, 7), (48, 23), (49, 26), (50, 4), (51, 26), (52, 20),
        (53, 15),
    ]
    check("Q27_13_terms", terms27, expected_Q27_13)
    check("Q27_13_count", len(terms27), 28)
    check("Q27_13_max_shift", max(k for k, _ in terms27), 53)
    check("Q27_13_mult3", [(k, v) for k, v in terms27 if v % 3 == 0], [(53, 15)])
    check("Q27_13_mult9", [(k, v) for k, v in terms27 if v % 9 == 0], [])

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

    check("P0_mod_3p42", P0 % MOD_Y, 77644377273628285415)
    check("BS1_mod_3p42", (B * S1) % MOD_Y, 107384716116039862206)
    check("B2e2_mod_3p42", (B * B * e2) % MOD_Y, 107384716116039862206)
    check("BS1_minus_B2e2_mod_3p42", (B * S1 - B * B * e2) % MOD_Y, 0)
    check("PB_direct_vs_quad_mod_3p44", PB_direct, PB_quad)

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
            if val < 48:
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
    for m in range(1, 14):
        vv = v3(cm[m])
        m_sub = 3 ** (39 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 46) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 53)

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
        for m in range(1, 14):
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

    check("y_366", eval_yk_fast(366), 67358405877762358306 if mutate == 3 else 67358405877762358305)
    check("y_367", eval_yk_fast(367), 65943156220529812272)
    check("y_368", eval_yk_fast(368), 101239316778540179790)

    expected_tower = {
        25: (35572428565388791677, 90957348989981467326),
        26: (2701703435345984178, 55384920424592675649),
        27: (101313878825474406675, 52683216989246691471),
        28: (24315330918113857602, 60788327295284644005),
        29: (36472996377170786403, 36472996377170786403),
        30: (0, 0),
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
