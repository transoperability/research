#!/usr/bin/env python3
"""Read-only exact verifier for tridecic window opening at modulus 3^40.

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 40          # 12,157,665,459,056,928,801
MOD_D = 3 ** 37          # 450,283,905,890,997,363
MOD_PREV = 3 ** 39       # 4,052,555,153,018,976,267
MOD_CHK = 3 ** 42
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10
N_SERIES = 120
N_EXT = 900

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


def truncation_splits(N_lim, exp_y):
    """Run direct Hensel vs m<=12 and m<=13 truncations modulo 3^exp_y."""
    mod_y = 3 ** exp_y
    mod_d = 3 ** (exp_y - 3)
    inv2 = pow(2, -1, mod_y)
    S = hensel_S_mod(N_lim, mod_y)
    T = [0] * (N_lim + 1)
    q = [0] * (N_lim + 1)
    A = [0] * (N_lim + 1)
    A[0] = 1
    A[1] = inv2
    for k in range(2, N_lim + 1):
        T[k] = (pow(3, k - 1, mod_y) * S[k] * inv2) % mod_y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * inv2) % mod_d
    div27_T = all(T[k] % 27 == 0 for k in range(N_lim + 1))

    y = [0] * (N_lim + 1)
    y[0] = 1
    for k in range(1, N_lim + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % mod_y
        y[k] = ((A[k] - conv) * inv2) % mod_y
    gam = pow_gamma_series(1, N_lim, mod_y)
    d_direct = [(((y[k] - gam[k]) % mod_y) // 27) % mod_d for k in range(N_lim + 1)]

    d_dodec = [0] * (N_lim + 1)
    d_tridec = [0] * (N_lim + 1)
    exp_d = exp_y - 3
    for m in range(1, 14):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        vv = v3(f_cat.numerator)
        if vv >= exp_d:
            continue
        cm_m = (f_cat.numerator * pow(f_cat.denominator, -1, mod_d)) % mod_d
        m_sub = 3 ** (exp_d - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_lim, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_lim, m_sub)
        term = poly_mul(qpow, gm, N_lim, m_sub)
        for k in range(N_lim + 1):
            add = (cm_m * term[k]) % mod_d
            if m <= 12:
                d_dodec[k] = (d_dodec[k] + add) % mod_d
            d_tridec[k] = (d_tridec[k] + add) % mod_d

    mm_tri = [k for k in range(N_lim) if d_tridec[k] != d_direct[k]]
    mm_dod = [k for k in range(N_lim) if d_dodec[k] != d_direct[k]]
    split = (
        len([k for k in mm_dod if k % 3 == 0]),
        len([k for k in mm_dod if k % 3 == 1]),
        len([k for k in mm_dod if k % 3 == 2]),
    )
    return len(mm_tri), len(mm_dod), split, div27_T


def main():
    args = sys.argv[1:]
    if set(args) - {"--negative"}:
        print("usage: verify_mod12157665459056928801_tridecic.py [--negative]")
        sys.exit(2)
    negative = "--negative" in args

    check("MOD_Y", MOD_Y, 12157665459056928801)
    check("MOD_D", MOD_D, 450283905890997363)
    check("MOD_PREV", MOD_PREV, 4052555153018976267)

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

    # Anchors
    expected_T = {
        35: 4953122964800970993,
        36: 350220815692997949,
        37: 11707381553165931438,
        38: 0,
        39: 5403406870691968356,
        40: 0,
        41: 0,
        42: 0,
    }
    expected_q = {
        35: 316866452293664811,
        36: 231627523606480125,
        37: 216803362095665397,
        38: 0,
        39: 100063090197999414,
        40: 0,
        41: 0,
        42: 0,
    }
    for k, val in expected_T.items():
        exp_val = val + (1 if negative and k == 35 else 0)
        check(f"T[{k}]", T[k], exp_val)
        check(f"q[{k}]", q[k], expected_q[k])

    # Exact Catalan binomial weights
    cm = {}
    f_cats = {}
    for m in range(1, 17):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        f_cats[m] = f_cat
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C12", v3(catalan(12)), 0)
    check("C12_exact", catalan(12), 208012)
    check("c13_exact_fraction", f_cats[13], Fraction(3 ** 36 * 52003, 1024))
    check("c12_mod_D", cm[12], 122299332464221506)
    check("c13_mod_D", cm[13], 150094635296999121)
    check("c13_congr_3p36_mod_D", cm[13], 3 ** 36)
    check("c14_mod_D", cm[14], 0)
    check("c15_mod_D", cm[15], 0)
    check("c16_mod_D", cm[16], 0)

    # Hensel branch series y
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y
    gam = pow_gamma_series(1, N_SERIES, MOD_Y)
    check("div_by_27_all", all(((y[k] - gam[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)), True)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N_SERIES + 1)]

    # Truncation tests m=1..13 vs m=1..12
    d_dodec = [0] * (N_SERIES + 1)
    d_tridec = [0] * (N_SERIES + 1)
    for m in range(1, 14):
        vv = v3(cm[m])
        m_sub = 3 ** (37 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_SERIES, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_SERIES, m_sub)
        term = poly_mul(qpow, gm, N_SERIES, m_sub)
        for k in range(N_SERIES + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 12:
                d_dodec[k] = (d_dodec[k] + add) % MOD_D
            d_tridec[k] = (d_tridec[k] + add) % MOD_D

    mm_tri = [k for k in range(N_SERIES) if d_tridec[k] != d_direct[k]]
    mm_dod = [k for k in range(N_SERIES) if d_dodec[k] != d_direct[k]]
    check("tridecic_mismatches", len(mm_tri), 0)
    check("dodecic_only_mismatches", len(mm_dod), 35)
    check("dodecic_only_first", mm_dod[0], 26)
    check("mm_mod3_0", len([k for k in mm_dod if k % 3 == 0]), 22)
    check("mm_mod3_1", len([k for k in mm_dod if k % 3 == 1]), 0)
    check("mm_mod3_2", len([k for k in mm_dod if k % 3 == 2]), 13)

    # Extended checks: k < 900 at 3^40, and k < 120 at 3^41, 3^42
    tri900, dod900, split900, div27_900 = truncation_splits(N_EXT, 40)
    check("ext_900_div27_T", div27_900, True)
    check("ext_900_tridecic_mismatches", tri900, 0)
    check("ext_900_dodecic_mismatches", dod900, 168)
    check("ext_900_split", split900, (108, 0, 60))

    tri41, dod41, split41, _ = truncation_splits(N_SERIES, 41)
    check("mod_3p41_tridecic_mismatches", tri41, 0)
    check("mod_3p41_dodecic_mismatches", dod41, 66)
    check("mod_3p41_split", split41, (31, 14, 21))

    tri42, dod42, split42, _ = truncation_splits(N_SERIES, 42)
    check("mod_3p42_tridecic_mismatches", tri42, 0)
    check("mod_3p42_dodecic_mismatches", dod42, 85)
    check("mod_3p42_split", split42, (31, 25, 29))

    # Q_3^13 mod 3
    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_13 = poly_pow_dict(Q3, 13, 3)
    terms3 = sorted((k, v) for k, v in Q3_13.items() if k < N_SERIES)
    expected_Q3_13 = [
        (26, 1), (27, 2), (28, 2), (29, 2), (30, 1), (31, 1), (32, 2), (33, 1), (34, 1),
        (35, 2), (36, 1), (37, 1), (38, 1), (39, 2), (40, 2), (41, 1), (42, 2), (43, 2),
        (44, 2), (45, 1), (46, 1), (47, 1), (48, 2), (49, 2), (50, 1), (51, 2), (52, 2),
    ]
    check("Q3_13_terms", terms3, expected_Q3_13)
    check("Q3_13_count", len(terms3), 27)
    check("Q3_13_max_shift", max(k for k, _ in terms3), 52)
    check("Q3_13_mod3_0", len([1 for k, _ in terms3 if k % 3 == 0]), 9)
    check("Q3_13_mod3_1", len([1 for k, _ in terms3 if k % 3 == 1]), 9)
    check("Q3_13_mod3_2", len([1 for k, _ in terms3 if k % 3 == 2]), 9)

    # Wolstenholme B = 3^10 mod 3^40 (cross-checked mod 3^42)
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

    check("P0_mod_3p40", P0 % MOD_Y, 4698384519286712609)
    check("BS1_mod_3p40", (B * S1) % MOD_Y, 10123392443584431798)
    check("B2e2_mod_3p40", (B * B * e2) % MOD_Y, 10123392443584431798)
    check("BS1_minus_B2e2_mod_3p40", (B * S1 - B * B * e2) % MOD_Y, 0)
    check("PB_direct_vs_quad_mod_3p42", PB_direct, PB_quad)

    # Computational observation check for n = 2, 3, 4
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
            if val < 46:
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
        m_sub = 3 ** (37 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 45) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 52)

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

    # Sanity checks
    for kt in (58, 80, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    # Base block m = 122
    check("y_366", eval_yk_fast(366), 6570078582477714300)
    check("y_367", eval_yk_fast(367), 5154828925245168267)
    check("y_368", eval_yk_fast(368), 3977993106084749382)

    # Twin repunit tower m = 24..28
    expected_tower = {
        24: (300189270593998242, 6153880047176963961),
        25: (11257097647274934075, 5853690776582965719),
        26: (2701703435345984178, 6754258588364960445),
        27: (4052555153018976267, 4052555153018976267),
        28: (0, 0),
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
