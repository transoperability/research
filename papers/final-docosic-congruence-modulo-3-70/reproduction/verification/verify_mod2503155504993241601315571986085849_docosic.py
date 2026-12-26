"""Exact 3-adic verifier for MOD2503155504993241601315571986085849-DOCOSIC.

Certifies the final (third) level of the docosic window (m = 22) at precision
3^70 = 2503155504993241601315571986085849 (M_D = 3^67, mod 27), using the
upgraded block size B = 3^15 = 14348907 computed via unit-division
3-adic polynomial shift-lifting.

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes.
Usage:
  python3 -I -B verify_mod2503155504993241601315571986085849_docosic.py
  python3 -I -B verify_mod2503155504993241601315571986085849_docosic.py --mutate {1,2,3}
  python3 -I -B verify_mod2503155504993241601315571986085849_docosic.py --negative
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 70
MOD_D = 3 ** 67
MOD_PREV = 3 ** 69
MOD_CHK = 3 ** 73
MOD_72 = 3 ** 72
MOD_75 = 3 ** 75
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 15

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
        n //= 3
        c += 1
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
    """Unit-division 3-adic polynomial shift-lifting for B_k = 3^k."""
    d = (80 // r_start) + 1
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

    levels = {r_start: (Bk, P0, F[:])}
    for k in range(r_start, r_target):
        Bk = 3 ** k
        f1 = shift_poly(F, Bk)
        f2 = shift_poly(F, (2 * Bk) % mod)
        v1 = f1[0]
        v2 = f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1 = pow(v1, -1, mod)
        iv2 = pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
        levels[k + 1] = (3 * Bk, P0, F[:])
    return levels


def eval_poly(poly, x, mod):
    res = 0
    for c in reversed(poly):
        res = (res * x + c) % mod
    return res


def main(mutate=0):
    check("MOD_Y", MOD_Y, 2503155504993241601315571986085849 + (1 if mutate == 1 else 0))
    check("MOD_D", MOD_D, 92709463147897837085761925410587)
    check("MOD_PREV", MOD_PREV, 834385168331080533771857328695283)
    check("MOD_CHK", MOD_CHK, 67585198634817523235520443624317923)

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

    check("T_div_27_all_k_2_to_119", all(T[k] % 27 == 0 for k in range(2, N_SERIES)), True)

    expected_T = {
        64: 1033538829908046257882012575873581,
        65: 2437915512407683864107072853389510,
        66: 298730492365448586165232870767447,
        67: 92709463147897837085761925410587,
        68: 2132317652401650252972524284443501,
        69: 278128389443693511257285776231761,
        70: 834385168331080533771857328695283,
        71: 0,
        72: 0,
    }
    expected_q = {
        64: 65494339535209034429584899295545,
        65: 45146583563105256742723571359065,
        66: 51886777728864633101496386238024,
        67: 48071573484095174785209887249934,
        68: 85842095507312812116446227232025,
        69: 51505257304387687269867736339215,
        70: 61806308765265224723841283607058,
        71: 0,
        72: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 26):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c21_mod_D", cm[21], 82154064737369002410702611543538)
    check("c22_mod_D", cm[22], 54938941124680199754525585428496 + (1 if mutate == 2 else 0))
    check("v3_C21", v3(catalan(21)), 1)
    check("v3_C22", v3(catalan(22)), 1)
    check("c22_v3", v3(cm[22]), 64)
    check("c22_u3", (cm[22] // (3 ** 64)) % 3, 1)
    check("c22_u9", (cm[22] // (3 ** 64)) % 9, 7)
    check("c22_u27", (cm[22] // (3 ** 64)) % 27, 16)
    check("c23_mod_D", cm[23], 0)
    check("c24_mod_D", cm[24], 0)
    check("c25_mod_D", cm[25], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_hen = [0] * N_SERIES
    d_doc = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 23):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 21:
                d_hen[k] = (d_hen[k] + add) % MOD_D
            d_doc[k] = (d_doc[k] + add) % MOD_D

    mm_doc = [k for k in range(N_SERIES) if d_doc[k] != d_direct[k]]
    mm_hen = [k for k in range(N_SERIES) if d_hen[k] != d_direct[k]]
    check("docosic_mismatches", len(mm_doc), 0)
    check("hen_only_mismatches", len(mm_hen), 68)
    check("hen_only_first", mm_hen[0], 44)
    check("hen_only_last", mm_hen[-1], 119)
    check("mm_hen_split", (sum(k % 3 == 0 for k in mm_hen), sum(k % 3 == 1 for k in mm_hen), sum(k % 3 == 2 for k in mm_hen)), (24, 18, 26))
    sub64 = [k for k in mm_hen if v3((d_direct[k] - d_hen[k]) % MOD_D) == 64]
    sub65 = [k for k in mm_hen if v3((d_direct[k] - d_hen[k]) % MOD_D) == 65]
    sub66 = [k for k in mm_hen if v3((d_direct[k] - d_hen[k]) % MOD_D) == 66]
    check("mm_hen_v64", (len(sub64), (sum(k % 3 == 0 for k in sub64), sum(k % 3 == 1 for k in sub64), sum(k % 3 == 2 for k in sub64))), (31, (18, 0, 13)))
    check("mm_hen_v65", (len(sub65), (sum(k % 3 == 0 for k in sub65), sum(k % 3 == 1 for k in sub65), sum(k % 3 == 2 for k in sub65))), (24, (4, 12, 8)))
    check("mm_hen_v66", (len(sub66), (sum(k % 3 == 0 for k in sub66), sum(k % 3 == 1 for k in sub66), sum(k % 3 == 2 for k in sub66))), (13, (2, 6, 5)))

    # Mod-27 support of Q_27(sigma)^22
    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_terms", sorted(Q27.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_22 = poly_pow_dict(Q27, 22, 27)
    terms27 = sorted((k, v) for k, v in Q27_22.items() if k < N_SERIES)
    expected_Q27_22 = [
        (44, 10), (45, 8), (46, 14), (47, 26), (48, 16), (49, 4), (50, 2), (51, 22),
        (52, 10), (53, 19), (54, 2), (55, 26), (56, 20), (57, 4), (58, 10), (59, 20),
        (60, 22), (61, 19), (62, 26), (63, 22), (64, 25), (65, 10), (66, 20), (67, 5),
        (68, 7), (69, 14), (70, 17), (71, 2), (72, 4), (73, 16), (74, 16), (75, 23),
        (76, 8), (77, 1), (78, 11), (79, 23), (80, 19), (81, 23), (82, 11), (83, 8),
        (84, 16), (85, 22), (86, 14), (87, 10), (88, 7), (89, 12),
    ]
    check("Q27_22_terms", terms27, expected_Q27_22)
    check("Q27_22_count", len(terms27), 46)
    check("Q27_22_split", (sum(k % 3 == 0 for k, _ in terms27), sum(k % 3 == 1 for k, _ in terms27), sum(k % 3 == 2 for k, _ in terms27)), (15, 15, 16))
    u0 = [(k, v) for k, v in terms27 if v3(v) == 0]
    u1 = [(k, v) for k, v in terms27 if v3(v) == 1]
    u2 = [(k, v) for k, v in terms27 if v3(v) == 2]
    check("Q27_22_v0_split", (len(u0), (sum(k % 3 == 0 for k, _ in u0), sum(k % 3 == 1 for k, _ in u0), sum(k % 3 == 2 for k, _ in u0))), (45, (15, 15, 15)))
    check("Q27_22_v1_split", (len(u1), (sum(k % 3 == 0 for k, _ in u1), sum(k % 3 == 1 for k, _ in u1), sum(k % 3 == 2 for k, _ in u1))), (1, (0, 0, 1)))
    check("Q27_22_v2_count", len(u2), 0)

    # Upgraded block size B = 3^15 via unit-division 3-adic polynomial shift-lifting
    levels = lift_block_polys(7, 15, MOD_75)
    B14, _P0_14, F14 = levels[14]
    check("B14_defect_mod_3p72", (B14 * F14[1] - B14 * B14 * F14[2]) % MOD_72, (11 * (3 ** 69)) % MOD_72)

    B15, P0, F15 = levels[15]
    S1 = F15[1]
    e2 = F15[2]
    check("B15_P0_mod_3p70", P0 % MOD_Y, 1172194733955294004985757085926293)
    check("B15_BS1_mod_3p70", (B15 * S1) % MOD_Y, 1386621038164324033654596918317241)
    check("B15_B2e2_mod_3p70", (B15 * B15 * e2) % MOD_Y, 1386621038164324033654596918317241)
    check("B15_BS1_minus_B2e2_mod_3p73", (B15 * S1 - B15 * B15 * e2) % MOD_CHK, 0)
    check("B15_defect_mod_3p75", (B15 * S1 - B15 * B15 * e2) % MOD_75, 405511191808905139413122661745907538)
    check("B15_defect_v3", v3((B15 * S1 - B15 * B15 * e2) % MOD_75), 74 + (1 if mutate == 3 else 0))

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0 % mod
        bs1_m = (B15 * S1) % mod
        b2e2_m = (B15 * B15 * e2) % mod
        while n > 0:
            qb, rem = divmod(n, B15)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B15) % mod
            for r in range(14, 6, -1):
                Br, P0r, Fr = levels[r]
                cnt, rem = divmod(rem, Br)
                for _ in range(cnt):
                    res = (res * (P0r % mod) * eval_poly(Fr, offset, mod)) % mod
                    offset = (offset + Br) % mod
            for j in range(1, rem + 1):
                if j % 3 != 0:
                    res = (res * (offset + j)) % mod
            n //= 3
        return res

    def v3_fact(n):
        c = 0
        while n > 0:
            n //= 3
            c += n
        return c

    def comb_window_mod(lo, hi, mod_w):
        u_2lo = u3_fact_fast(2 * lo, mod_w)
        u_lo = u3_fact_fast(lo, mod_w)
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
    for m in range(1, 23):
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
        for m in range(1, 23):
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

    check("y_366", eval_yk_fast(366), 2063580631459630069259776735851669)
    check("y_367", eval_yk_fast(367), 2050531841159378887459936653111960)
    check("y_368", eval_yk_fast(368), 2106915712468280243986045527987102)

    expected_tower = {
        55: (2317736578697445927144048135264675, 1205223020922671882114905030337631),
        56: (556256778887387022514571552463522, 1390641947218467556286428881158805),
        57: (834385168331080533771857328695283, 834385168331080533771857328695283),
        58: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 2 and argv[1] == "--negative":
        return 1
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    print(
        "usage: verify_mod2503155504993241601315571986085849_docosic.py [--mutate {1,2,3} | --negative]",
        file=sys.stderr,
    )
    sys.exit(2)


if __name__ == "__main__":
    main(parse_args(sys.argv))
