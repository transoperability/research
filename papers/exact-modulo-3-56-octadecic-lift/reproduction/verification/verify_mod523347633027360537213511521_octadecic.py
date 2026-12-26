#!/usr/bin/env python3
"""Read-only exact verifier for MOD523347633027360537213511521-OCTADECIC (3^56).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 56          # 523,347,633,027,360,537,213,511,521
MOD_D = 3 ** 53          # 19,383,245,667,680,019,896,796,723
MOD_PREV = 3 ** 55       # 174,449,211,009,120,179,071,170,507
MOD_CHK = 3 ** 58        # 4,710,128,697,246,244,834,921,603,689
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 12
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
    mutate = 0
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            mutate = 1
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                sys.stderr.write(f"usage error: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        elif arg.startswith("--mutate="):
            val = arg.split("=", 1)[1]
            if val not in ("1", "2", "3"):
                sys.stderr.write(f"usage error: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(val)
            i += 1
        else:
            sys.stderr.write(f"usage error: unknown argument {arg!r}\n")
            sys.exit(2)
    return mutate


def main():
    mutate = parse_args(sys.argv[1:])
    check("MOD_Y", MOD_Y, 523347633027360537213511521)
    check("MOD_D", MOD_D, 19383245667680019896796723)
    check("MOD_PREV", MOD_PREV, 174449211009120179071170507)
    check("MOD_CHK", MOD_CHK, 4710128697246244834921603689)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    T_div_bad = 0
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        if T[k] % 27 != 0:
            T_div_bad += 1
        q[k] = ((T[k] // 27) * INV2) % MOD_D
    check("T_div_27_all", T_div_bad, 0)

    expected_T = {
        51: 246956907765997290536965656,
        52: 413509240910507091131663424,
        53: 432892486578187111028460147,
        54: 135682719673760139277577061,
        55: 116299474006080119380780338,
        56: 348898422018240358142341014,
        57: 0,
        58: 0,
    }
    expected_q = {
        51: 4573276069740690565499364,
        52: 7657578535379760946882656,
        53: 17708150363065697189666142,
        54: 12204265790761494009094233,
        55: 2153693963075557766310747,
        56: 6461081889226673298932241,
        57: 0,
        58: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 22):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C17", v3(catalan(17)), 1)
    check("v3_C18", v3(catalan(18)), 1)
    check("v3_C19", v3(catalan(19)), 1)
    check("v3_C20", v3(catalan(20)), 1)
    check("c15_mod_D", cm[15], 2866668096256492298916591)
    check("c16_mod_D", cm[16], 8721131109738061078394136)
    check("c17_mod_D", cm[17], 5025285913842968121391743)
    check("c18_mod_D", cm[18], 12922163778453346597864482)
    check("c18_v3", v3(cm[18]), 52)
    check("c18_u3", (cm[18] // (3 ** 52)) % 3, 1 if mutate == 1 else 2)
    check("c18_u9", (cm[18] // (3 ** 52)) % 9, 2)
    check("c18_u27", (cm[18] // (3 ** 52)) % 27, 2)
    check("c19_mod_D", cm[19], 0)
    check("c20_mod_D", cm[20], 0)
    check("c21_mod_D", cm[21], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    yg_div_bad = sum(1 for k in range(N_SERIES) if ((y[k] - gamma[k]) % MOD_Y) % 27 != 0)
    check("y_minus_gamma_div_27_all", yg_div_bad, 0)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_hept = [0] * N_SERIES
    d_oct = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 19):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 17:
                d_hept[k] = (d_hept[k] + add) % MOD_D
            d_oct[k] = (d_oct[k] + add) % MOD_D

    mm_oct = [k for k in range(N_SERIES) if d_oct[k] != d_direct[k]]
    mm_hept = [k for k in range(N_SERIES) if d_hept[k] != d_direct[k]]
    check("octadecic_mismatches", len(mm_oct), 0)
    check("heptadecic_only_mismatches", len(mm_hept), 38 if mutate == 2 else 39)
    check("heptadecic_only_first", mm_hept[0], 36)
    check("mm_hept_split", (sum(k % 3 == 0 for k in mm_hept), sum(k % 3 == 1 for k in mm_hept), sum(k % 3 == 2 for k in mm_hept)), (13, 13, 13))

    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_18 = poly_pow_dict(Q3, 18, 3)
    terms3 = sorted((k, v) for k, v in Q3_18.items() if k < N_SERIES)
    expected_Q3_18 = [(36, 1), (45, 1), (54, 2), (63, 2), (72, 1)]
    check("Q3_18_terms", terms3, expected_Q3_18)
    check("Q3_18_count", len(terms3), 5)
    check("Q3_18_max_shift", max(k for k, _ in terms3), 72)
    check("Q3_18_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (5, 0, 0))
    check("Q3_18_res_counts", {r: sum(v == r for _, v in terms3) for r in (1, 2)}, {1: 3, 2: 2})

    # Block size B = 3^12: exact quadratic shift mod 3^58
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
    check("B12_P0_mod_3p56", P0 % MOD_Y, 20636373212924089573429577)
    check("B12_BS1_mod_3p56", (B * S1) % MOD_Y, 319064289322461760003128813)
    check("B12_B2e2_mod_3p56", (B * B * e2) % MOD_Y, 319064289322461760003128813)
    check("B12_BS1_minus_B2e2_mod_3p58", (B * S1 - B * B * e2) % MOD_CHK, 1 if mutate == 3 else 0)
    check("B12_PB_direct_vs_quad_mod_3p58", PB_direct, PB_quad)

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
            if val < 64:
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
    for m in range(1, 19):
        vv = v3(cm[m])
        m_sub = 3 ** (53 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 57) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 72)

    eval_div_bad = 0

    def eval_yk_fast(k):
        nonlocal eval_div_bad
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        extra = max(3, vd0)
        mod_w = MOD_Y * (3 ** extra)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        if cw[k] % (3 ** vd0) != 0:
            eval_div_bad += 1
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 19):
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
                if total % (3 ** vden) != 0:
                    eval_div_bad += 1
                total = ((total // (3 ** vden)) * inv_den_u) % m_sub
                if x % 2 == 1:
                    total = (-total) % m_sub
                gx = (total * pow(8, -x, m_sub)) % m_sub
                tm = (tm + coeff * gx) % m_sub
            dk = (dk + cm[m] * tm) % MOD_D
        return (yk + 27 * dk) % MOD_Y

    for kt in (70, 85, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 503875059403965949481599350)
    check("y_367", eval_yk_fast(367), 340109079402440453881612734)
    check("y_368", eval_yk_fast(368), 307478512016768790665749899)

    expected_tower = {
        31: (109545258644970124471527186, 369145640024102799627452001),
        32: (194711857092450163798929963, 462605979009773212758178560),
        33: (462559694777370583030233153, 182224962052761973365998883),
        34: (182363814749969862549835104, 500020379896435154329026393),
        35: (499603821804811486777517730, 69981759392776148653455384),
        36: (71231433667647151307981373, 313402354849032091253145369),
        37: (309653332024419083289567402, 106488201507624800667586935),
        38: (117735269981463824558320836, 203883028504486135210750716),
        39: (170141823082969063538549013, 435046180541262668794770894),
        40: (12922163778453346597864482, 264904357458293605256221881),
        41: (484581141692000497419918075, 251982193679840258658357399),
        42: (116299474006080119380780338, 290748685015200298451950845),
        43: (174449211009120179071170507, 174449211009120179071170507),
        44: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    check("eval_exact_div_all", eval_div_bad, 0)
    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
