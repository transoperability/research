#!/usr/bin/env python3
"""Read-only exact verifier for MOD2153693963075557766310747-HEXADECIC (3^51).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
Usage:
  python3 -I -B verify_mod2153693963075557766310747_hexadecic.py
  python3 -I -B verify_mod2153693963075557766310747_hexadecic.py --mutate {1,2,3}
  python3 -I -B verify_mod2153693963075557766310747_hexadecic.py --negative
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 51          # 2,153,693,963,075,557,766,310,747
MOD_D = 3 ** 48          # 79,766,443,076,872,509,863,361
MOD_PREV = 3 ** 50       # 717,897,987,691,852,588,770,249
MOD_CHK = 3 ** 53        # 19,383,245,667,680,019,896,796,723
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 11
N_SERIES = 120
N_BASE = 368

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


def main(mutate=0):
    check("MOD_Y", MOD_Y, 2153693963075557766310747 + (1 if mutate == 1 else 0))
    check("MOD_D", MOD_D, 79766443076872509863361)
    check("MOD_PREV", MOD_PREV, 717897987691852588770249)
    check("MOD_CHK", MOD_CHK, 19383245667680019896796723)

    S = hensel_S_mod(N_BASE, MOD_Y)
    T = [0] * (N_BASE + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_BASE + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_BASE + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        if k <= N_SERIES:
            q[k] = ((T[k] // 27) * INV2) % MOD_D

    check("T_div_27_all_k_2_to_119", all(T[k] % 27 == 0 for k in range(2, N_SERIES)), True)

    expected_T = {
        48: 611542730256022575619101,
        49: 1595328861537450197267220,
        50: 1435795975383705177540498,
        51: 1435795975383705177540498,
        52: 0,
        53: 0,
    }
    expected_q = {
        48: 51208086913547784109812,
        49: 29543127065508336986430,
        50: 26588814358957503287787,
        51: 26588814358957503287787,
        52: 0,
        53: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 20):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C15", v3(catalan(15)), 2)
    check("v3_C16", v3(catalan(16)), 2)
    check("v3_C17", v3(catalan(17)), 1)
    check("v3_C18", v3(catalan(18)), 1)
    check("c13_mod_D", cm[13], 73308621393219122682336)
    check("c14_mod_D", cm[14], 20781502824681310297176)
    check("c15_mod_D", cm[15], 74842588565954453698956)
    check("c16_mod_D", cm[16], 26588814358957503287787 + (1 if mutate == 2 else 0))
    check("c16_v3", v3(cm[16]), 47)
    check("c16_u9", (cm[16] // (3 ** 47)) % 9, 1)
    check("c17_mod_D", cm[17], 0)
    check("c18_mod_D", cm[18], 0)
    check("c19_mod_D", cm[19], 0)

    y = [0] * (N_BASE + 1)
    y[0] = 1
    for k in range(1, N_BASE + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    check("y_366_direct", y[366], 2064366007360989931195299)
    check("y_367_direct", y[367], 1979127199577884570825455)
    check("y_368_direct", y[368], 1653969260039587849623825)

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_pent = [0] * N_SERIES
    d_hex = [0] * N_SERIES
    term16 = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 17):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m == 16:
                term16[k] = add
            if m <= 15:
                d_pent[k] = (d_pent[k] + add) % MOD_D
            d_hex[k] = (d_hex[k] + add) % MOD_D

    mm_hex = [k for k in range(N_SERIES) if d_hex[k] != d_direct[k]]
    mm_pent = [k for k in range(N_SERIES) if d_pent[k] != d_direct[k]]
    check("hexadecic_mismatches", len(mm_hex), 0)
    check("pentadecic_only_mismatches", len(mm_pent), 29)
    check("pentadecic_only_first", mm_pent[0], 32)
    check("mm_pent_split", (sum(k % 3 == 0 for k in mm_pent), sum(k % 3 == 1 for k in mm_pent), sum(k % 3 == 2 for k in mm_pent)), (15, 0, 14))
    v47 = [k for k in mm_pent if v3(term16[k]) == 47]
    check("v47_split", (len(v47), sum(k % 3 == 0 for k in v47), sum(k % 3 == 1 for k in v47), sum(k % 3 == 2 for k in v47)), (29, 15, 0, 14))

    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_16 = poly_pow_dict(Q3, 16, 3)
    terms3 = sorted((k, v) for k, v in Q3_16.items() if k < N_SERIES)
    expected_Q3_16 = [
        (32, 1), (33, 2), (34, 2), (35, 1), (36, 2), (37, 2), (38, 2), (39, 1),
        (40, 1), (41, 1), (42, 2), (43, 2), (47, 1), (48, 2), (49, 2), (53, 1),
        (54, 2), (55, 2), (56, 1), (57, 2), (58, 2), (59, 1), (60, 2), (61, 2),
        (62, 2), (63, 1), (64, 1),
    ]
    check("Q3_16_terms", terms3, expected_Q3_16)
    check("Q3_16_count", len(terms3), 27)
    check("Q3_16_max_shift", max(k for k, _ in terms3), 64)
    check("Q3_16_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (9, 9, 9))

    # Block size B = 3^11: exact quadratic shift mod 3^53
    P0 = 1
    S1 = 0
    S2 = 0
    S3 = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % MOD_CHK
        ij = pow(j, -1, MOD_CHK)
        ij2 = (ij * ij) % MOD_CHK
        S1 = (S1 + ij) % MOD_CHK
        S2 = (S2 + ij2) % MOD_CHK
        S3 = (S3 + ij2 * ij) % MOD_CHK
    e2 = ((S1 * S1 - S2) * pow(2, -1, MOD_CHK)) % MOD_CHK
    num_e3 = (S1 * S1 * S1 - 3 * S1 * S2 + 2 * S3) % MOD_CHK
    v3_b3e3_lb = 33 + v3(num_e3) - 1
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK
    PB_direct = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        PB_direct = (PB_direct * (B + j)) % MOD_CHK
    check("B11_P0_mod_3p51", P0 % MOD_Y, 358881419477743015866668)
    check("B11_BS1_mod_3p51", (B * S1) % MOD_Y, 1048726085454128205599184)
    check("B11_B2e2_mod_3p51", (B * B * e2) % MOD_Y, 1048726085454128205599184)
    check("B11_BS1_minus_B2e2_mod_3p53", (B * S1 - B * B * e2) % MOD_CHK, 0)
    check("B11_PB_direct_vs_quad_mod_3p53", PB_direct, PB_quad)
    check("B11_v3_B3e3_ge_53", v3_b3e3_lb >= 53, True)

    def u3_fact_direct(n, mod):
        res = 1
        while n > 0:
            for j in range(1, n + 1):
                if j % 3 != 0:
                    res = (res * j) % mod
            n //= 3
        return res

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

    # Direct q_b > 0 factorial checks (exercising the shifted block path)
    check("u3_fact_qb1", u3_fact_mod_shifted(B + 65, MOD_Y), u3_fact_direct(B + 65, MOD_Y))
    check("u3_fact_qb2", u3_fact_mod_shifted(2 * B + 65, MOD_Y), u3_fact_direct(2 * B + 65, MOD_Y))
    check("u3_fact_qb3", u3_fact_mod_shifted(3 * B + 17, MOD_Y), u3_fact_direct(3 * B + 17, MOD_Y))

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
            if val < 58:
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
    for m in range(1, 17):
        vv = v3(cm[m])
        m_sub = 3 ** (48 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 52) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 64)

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
        for m in range(1, 17):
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

    for kt in (65, 80, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 2064366007360989931195299)
    check("y_367", eval_yk_fast(367), 1979127199577884570825455)
    check("y_368", eval_yk_fast(368), 1653969260039587849623825 + (1 if mutate == 3 else 0))

    expected_tower = {
        31: (1860560491192236155989836, 863972338182421588314264),
        32: (879400415649964830962733, 1715470911603850767678702),
        33: (1669186679201221039733295, 1314669154415120995896135),
        34: (1453521851623010179732356, 363380462905752544933089),
        35: (2100516334357642759735173, 1063552574358300131511480),
        36: (159532886153745019726722, 1116730203076215138087054),
        37: (1675095304614322707130581, 957197316922470118360332),
        38: (1435795975383705177540498, 1435795975383705177540498),
        39: (0, 0),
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
        "usage: verify_mod2153693963075557766310747_hexadecic.py [--mutate {1,2,3} | --negative]",
        file=sys.stderr,
    )
    sys.exit(2)


if __name__ == "__main__":
    main(parse_args(sys.argv))
