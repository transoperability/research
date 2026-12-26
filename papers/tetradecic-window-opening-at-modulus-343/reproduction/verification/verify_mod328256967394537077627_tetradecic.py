#!/usr/bin/env python3
"""Read-only exact verifier for MOD328256967394537077627-TETRADECIC (3^43).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
Usage:
    python3 -I -B verify_mod328256967394537077627_tetradecic.py
    python3 -I -B -O verify_mod328256967394537077627_tetradecic.py
    python3 -I -B verify_mod328256967394537077627_tetradecic.py --negative
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 43          # 328,256,967,394,537,077,627
MOD_D = 3 ** 40          # 12,157,665,459,056,928,801
MOD_PREV = 3 ** 42       # 109,418,989,131,512,359,209
MOD_CHK = 3 ** 45
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10
N_SERIES = 120
N_DIRECT = 400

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


def main():
    args = sys.argv[1:]
    if args == []:
        negative = False
    elif args == ["--negative"]:
        negative = True
    else:
        print(
            "usage: verify_mod328256967394537077627_tetradecic.py [--negative]",
            file=sys.stderr,
        )
        sys.exit(2)

    check("MOD_Y", MOD_Y, 328256967394537077627)
    check("MOD_D", MOD_D, 12157665459056928801)
    check("MOD_PREV", MOD_PREV, 109418989131512359209)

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
        37: 291333687111475293861,
        38: 182364981885853932015,
        39: 126980061461261256366,
        40: 48630661836227715204,
        41: 60788327295284644005,
        42: 36472996377170786403,
        43: 218837978263024718418,
        44: 0,
        45: 0,
    }
    expected_q = {
        37: 11473901009370599472,
        38: 9455962023710944623,
        39: 2351482619652986229,
        40: 900567811781994726,
        41: 7204542494255957808,
        42: 6754258588364960445,
        43: 4052555153018976267,
        44: 0,
        45: 0,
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
    check("c12_mod_D", cm[12], 4625138391374195136)
    check("c13_mod_D", cm[13], 10056340564898941107)
    check("c14_mod_D", cm[14], 4052555153018976267)
    f14_exact = Fraction((-1) ** 13 * (3 ** 39) * catalan(13), 2 ** 13)
    mod_u27 = 3 ** 42
    c14_mod42 = (f14_exact.numerator * pow(f14_exact.denominator, -1, mod_u27)) % mod_u27
    exp_c14_u3 = 2 if negative else 1
    check("c14_u3", (c14_mod42 // (3 ** 39)) % 3, exp_c14_u3)
    check("c14_u9", (c14_mod42 // (3 ** 39)) % 9, 7)
    check("c14_u27", (c14_mod42 // (3 ** 39)) % 27, 25)
    check("c15_mod_D", cm[15], 0)
    check("c16_mod_D", cm[16], 0)
    check("c17_mod_D", cm[17], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    check("T_div27_all_k", all(T[k] % 27 == 0 for k in range(N_SERIES)), True)
    check("y_minus_gamma_div27_all_k", all(((y[k] - gamma[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)), True)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_tridec = [0] * N_SERIES
    d_tetradec = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 15):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 13:
                d_tridec[k] = (d_tridec[k] + add) % MOD_D
            d_tetradec[k] = (d_tetradec[k] + add) % MOD_D

    mm_tet = [k for k in range(N_SERIES) if d_tetradec[k] != d_direct[k]]
    mm_tri = [k for k in range(N_SERIES) if d_tridec[k] != d_direct[k]]
    exp_mm_tri = 48 if negative else 47
    check("tetradecic_mismatches", len(mm_tet), 0)
    check("tridecic_only_mismatches", len(mm_tri), exp_mm_tri)
    check("tridecic_only_first", mm_tri[0], 28)
    check("mm_tri_r0", len([k for k in mm_tri if k % 3 == 0]), 21)
    check("mm_tri_r1", len([k for k in mm_tri if k % 3 == 1]), 13)
    check("mm_tri_r2", len([k for k in mm_tri if k % 3 == 2]), 13)

    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_14 = poly_pow_dict(Q3, 14, 3)
    terms3 = sorted((k, v) for k, v in Q3_14.items() if k < N_SERIES)
    expected_Q3_14 = [
        (28, 1), (29, 1), (30, 2), (31, 1), (33, 1), (35, 1), (36, 1),
        (38, 1), (39, 1), (40, 2), (42, 2), (44, 2), (45, 2), (46, 1),
        (48, 1), (49, 2), (51, 2), (53, 2), (54, 2), (55, 2), (56, 1),
    ]
    check("Q3_14_terms", terms3, expected_Q3_14)
    check("Q3_14_count", len(terms3), 21)
    check("Q3_14_max_shift", max(k for k, _ in terms3), 56)
    check("Q3_14_r0_count", sum(1 for k, _ in terms3 if k % 3 == 0), 9)
    check("Q3_14_r1_count", sum(1 for k, _ in terms3 if k % 3 == 1), 6)
    check("Q3_14_r2_count", sum(1 for k, _ in terms3 if k % 3 == 2), 6)
    check("Q3_14_coeff1", sum(1 for _, v in terms3 if v == 1), 11)
    check("Q3_14_coeff2", sum(1 for _, v in terms3 if v == 2), 10)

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

    check("P0_mod_3p43", P0 % MOD_Y, 187063366405140644624)
    check("BS1_mod_3p43", (B * S1) % MOD_Y, 107384716116039862206)
    check("B2e2_mod_3p43", (B * B * e2) % MOD_Y, 107384716116039862206)
    check("BS1_minus_B2e2_mod_3p43", (B * S1 - B * B * e2) % MOD_Y, 0)
    check("BS1_minus_B2e2_mod_3p45", (B * S1 - B * B * e2) % MOD_CHK, 0)
    check("PB_direct_vs_quad_mod_3p45", PB_direct, PB_quad)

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

    # Direct series summation to N_DIRECT = 400 to independently certify base block m = 122
    S_400 = hensel_S_mod(N_DIRECT, MOD_Y)
    A_400 = [0] * (N_DIRECT + 1)
    A_400[0] = 1
    A_400[1] = INV2
    for k in range(2, N_DIRECT + 1):
        A_400[k] = (pow(3, k - 1, MOD_Y) * S_400[k] * INV2) % MOD_Y
    y_400 = [0] * (N_DIRECT + 1)
    y_400[0] = 1
    for k in range(1, N_DIRECT + 1):
        conv = sum(y_400[i] * y_400[k - i] for i in range(1, k)) % MOD_Y
        y_400[k] = ((A_400[k] - conv) * INV2) % MOD_Y
    check("direct_y_366", y_400[366], 286196384140787076723)
    check("direct_y_367", y_400[367], 65943156220529812272)
    check("direct_y_368", y_400[368], 210658305910052538999)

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
            if val < 49:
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
        m_sub = 3 ** (40 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 46) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 56)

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

    exp_y366 = 286196384140787076724 if negative else 286196384140787076723
    check("y_366", eval_yk_fast(366), exp_y366)
    check("y_367", eval_yk_fast(367), 65943156220529812272)
    check("y_368", eval_yk_fast(368), 210658305910052538999)

    expected_tower = {
        26: (221539681698370702596, 55384920424592675649),
        27: (320151857088499125093, 162102206120759050680),
        28: (24315330918113857602, 170207316426797003214),
        29: (255310974640195504821, 145891985508683145612),
        30: (218837978263024718418, 218837978263024718418),
        31: (0, 0),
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
