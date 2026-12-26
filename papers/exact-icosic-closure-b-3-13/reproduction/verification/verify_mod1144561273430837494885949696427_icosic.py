#!/usr/bin/env python3
"""Read-only exact verifier for MOD1144561273430837494885949696427-ICOSIC (3^63).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 63          # 1,144,561,273,430,837,494,885,949,696,427
MOD_D = 3 ** 60          # 42,391,158,275,216,203,514,294,433,201
MOD_PREV = 3 ** 62       # 381,520,424,476,945,831,628,649,898,809
MOD_CHK = 3 ** 66        # 30,903,154,382,632,612,361,920,641,803,529
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 13              # 1,594,323 (exact mod 3^65; PB_quad breaks at 2*3^65 mod 3^66)
N_SERIES = 120

PASSED = 0
FAILED = 0
MUTATE = 0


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
    check("MOD_Y", MOD_Y, 1144561273430837494885949696427 + (1 if MUTATE == 1 else 0))
    check("MOD_D", MOD_D, 42391158275216203514294433201)
    check("MOD_PREV", MOD_PREV, 381520424476945831628649898809)
    check("MOD_CHK", MOD_CHK, 30903154382632612361920641803529)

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
        57: 280514331302665247946442175256,
        58: 554225143375974808909108700739,
        59: 4710128697246244834921603689,
        60: 918475095963017742809712719355,
        61: 169564633100864814057177732804,
        62: 635867374128243052714416498015,
        63: 381520424476945831628649898809,
        64: 0,
        65: 0,
    }
    expected_q = {
        57: 5194709838938245332341521764,
        58: 31459007718644672292501081429,
        59: 21282803743112661846682801854,
        60: 38204377210997319216586341033,
        61: 3140085798164163223281069126,
        62: 32970900880723713844451225823,
        63: 28260772183477469009529622134,
        64: 0,
        65: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 24):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c18_mod_D", cm[18], 34553865943584248802689624868)
    check("c19_mod_D", cm[19], 23899541908249464532750359459)
    check("c20_mod_D", cm[20], 37681029577969958679372829512)
    check("v3_C19", v3(catalan(19)), 1)
    check("v3_C20", v3(catalan(20)), 1)
    check("c20_v3", v3(cm[20]), 58)
    check("c20_u3", (cm[20] // (3 ** 58)) % 3, 2)
    check("c20_u9", (cm[20] // (3 ** 58)) % 9, 8)
    check("T_div_27_all_k_2_to_119", all(T[k] % 27 == 0 for k in range(2, N_SERIES)), True)
    f18 = Fraction((-1) ** 17 * (3 ** 51) * catalan(17), 2 ** 17)
    u18 = f18 / (3 ** v3(f18.numerator))
    check("c18_u27_exact", (u18.numerator * pow(u18.denominator, -1, 27)) % 27, 2)
    f19 = Fraction((-1) ** 18 * (3 ** 54) * catalan(18), 2 ** 18)
    u19 = f19 / (3 ** v3(f19.numerator))
    check("c19_u27_exact", (u19.numerator * pow(u19.denominator, -1, 27)) % 27, 2)
    f20 = Fraction((-1) ** 19 * (3 ** 57) * catalan(19), 2 ** 19)
    u20 = f20 / (3 ** 58)
    check("c20_u9_exact", (u20.numerator * pow(u20.denominator, -1, 9)) % 9, 8)
    check("c20_u27_exact", (u20.numerator * pow(u20.denominator, -1, 27)) % 27, 8 if MUTATE == 2 else 26)
    f21 = Fraction((-1) ** 20 * (3 ** 60) * catalan(20), 2 ** 20)
    u21 = f21 / (3 ** v3(f21.numerator))
    check("c21_u27_exact", (u21.numerator * pow(u21.denominator, -1, 27)) % 27, 25)
    f22 = Fraction((-1) ** 21 * (3 ** 63) * catalan(21), 2 ** 21)
    v22 = v3(f22.numerator)
    u22 = f22 / (3 ** v22)
    check("c22_v3_exact", v22, 64)
    check("c22_u27_exact", (u22.numerator * pow(u22.denominator, -1, 27)) % 27, 16)
    check("c21_mod_D", cm[21], 0)
    check("c22_mod_D", cm[22], 0)
    check("c23_mod_D", cm[23], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_non = [0] * N_SERIES
    d_ico = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 21):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 19:
                d_non[k] = (d_non[k] + add) % MOD_D
            d_ico[k] = (d_ico[k] + add) % MOD_D

    mm_ico = [k for k in range(N_SERIES) if d_ico[k] != d_direct[k]]
    mm_non = [k for k in range(N_SERIES) if d_non[k] != d_direct[k]]
    check("icosic_mismatches", len(mm_ico), 0)
    check("nonadecic_only_mismatches", len(mm_non), 65)
    check("nonadecic_only_first", mm_non[0], 40)
    check("mm_non_split", (sum(k % 3 == 0 for k in mm_non), sum(k % 3 == 1 for k in mm_non), sum(k % 3 == 2 for k in mm_non)), (23, 23, 19))
    sub58 = [k for k in mm_non if v3((d_direct[k] - d_non[k]) % MOD_D) == 58]
    sub59 = [k for k in mm_non if v3((d_direct[k] - d_non[k]) % MOD_D) == 59]
    check("mm_non_v58", (len(sub58), (sum(k % 3 == 0 for k in sub58), sum(k % 3 == 1 for k in sub58), sum(k % 3 == 2 for k in sub58))), (42, (12, 18, 12)))
    check("mm_non_v59", (len(sub59), (sum(k % 3 == 0 for k in sub59), sum(k % 3 == 1 for k in sub59), sum(k % 3 == 2 for k in sub59))), (23, (11, 5, 7)))

    # Mod-9 support of Q_9(sigma)^20
    Q9 = {k: q[k] % 9 for k in range(2, N_SERIES) if q[k] % 9 != 0}
    check("Q9_terms", sorted(Q9.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_20 = poly_pow_dict(Q9, 20, 9)
    terms9 = sorted((k, v) for k, v in Q9_20.items() if k < N_SERIES)
    expected_Q9_20 = [
        (40, 1), (41, 4), (42, 8), (43, 5), (44, 4), (45, 3), (46, 6), (47, 3),
        (49, 1), (50, 4), (51, 8), (52, 8), (53, 7), (55, 6), (57, 6), (58, 2),
        (59, 5), (60, 4), (61, 7), (62, 2), (63, 6), (65, 3), (66, 3), (67, 2),
        (68, 2), (69, 1), (70, 7), (71, 8), (72, 3), (73, 6), (74, 6), (75, 3),
        (76, 4), (77, 1), (78, 8), (79, 2), (80, 1), (81, 6),
    ]
    check("Q9_20_terms", terms9, expected_Q9_20)
    check("Q9_20_count", len(terms9), 38)
    zeros9 = [k for k in range(40, terms9[-1][0] + 1) if k not in Q9_20]
    check("Q9_20_zeros", zeros9, [48, 54, 56, 64])
    check("Q9_20_split", (sum(k % 3 == 0 for k, _ in terms9), sum(k % 3 == 1 for k, _ in terms9), sum(k % 3 == 2 for k, _ in terms9)), (12, 13, 13))
    check("Q9_20_res_counts", {r: sum(v == r for _, v in terms9) for r in range(1, 9)}, {1: 5, 2: 5, 3: 6, 4: 5, 5: 2, 6: 7, 7: 3, 8: 5})
    u_terms = [(k, v) for k, v in terms9 if v % 3 != 0]
    m3_terms = [(k, v) for k, v in terms9 if v % 3 == 0]
    check("Q9_20_unit_split", (len(u_terms), (sum(k % 3 == 0 for k, _ in u_terms), sum(k % 3 == 1 for k, _ in u_terms), sum(k % 3 == 2 for k, _ in u_terms))), (25, (5, 10, 10)))
    check("Q9_20_mult3_split", (len(m3_terms), (sum(k % 3 == 0 for k, _ in m3_terms), sum(k % 3 == 1 for k, _ in m3_terms), sum(k % 3 == 2 for k, _ in m3_terms))), (13, (7, 3, 3)))

    # Next-level preview: Q_27(sigma)^20 mod 27
    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    Q27_20 = poly_pow_dict(Q27, 20, 27)
    terms27 = sorted((k, v) for k, v in Q27_20.items() if k < N_SERIES)
    zeros27 = [k for k in range(40, terms27[-1][0] + 1) if k not in Q27_20]
    vdist27 = (sum(v3(v) == 0 for _, v in terms27), sum(v3(v) == 1 for _, v in terms27), sum(v3(v) == 2 for _, v in terms27))
    check("Q27_20_preview_summary", (len(terms27), terms27[0][0], terms27[-1][0], zeros27, vdist27), (42, 40, 82, [48], (25, 13, 4)))

    # Block size B = 3^13 stability & exact quadratic ceiling mod 3^66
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

    check("B13_P0_mod_3p63", P0 % MOD_Y, 769437944195434741533352192181)
    check("B13_BS1_mod_3p63", (B * S1) % MOD_Y, 757525198673859396272619464502)
    check("B13_B2e2_mod_3p63", (B * B * e2) % MOD_Y, 757525198673859396272619464502)
    check("B13_quad_balance_mod_3p66", (B * S1 - B * B * e2) % MOD_CHK, 2 * (3 ** 64))
    check("B13_PB_diff_mod_3p66", (PB_direct - PB_quad) % MOD_CHK, (2 if MUTATE != 3 else 1) * (3 ** 65))
    check("B13_PB_eq_mod_3p65", (PB_direct - PB_quad) % (3 ** 65), 0)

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
    for m in range(1, 21):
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
        for m in range(1, 21):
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

    check("y_366", eval_yk_fast(366), 1081216737260903475295382890215)
    check("y_367", eval_yk_fast(367), 622600444748934119200746811203)
    check("y_368", eval_yk_fast(368), 922969355539253395898086561422)

    expected_tower = {
        48: (84782316550432407028588866402, 593476215853026849200122064814),
        49: (890214323779540273800183097221, 508693899302594442171533198412),
        50: (763040848953891663257299797618, 763040848953891663257299797618),
        51: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


def parse_args(argv):
    if not argv:
        return 0
    if argv == ["--negative"]:
        return 1
    if len(argv) == 2 and argv[0] == "--mutate" and argv[1] in ("1", "2", "3"):
        return int(argv[1])
    print("usage: verify_mod1144561273430837494885949696427_icosic.py [--mutate {1,2,3} | --negative]", file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    MUTATE = parse_args(sys.argv[1:])
    main()
