#!/usr/bin/env python3
"""Read-only exact verifier for MOD381520424476945831628649898809-ICOSIC (3^62).

Pure Python standard library only (fractions, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI options:
  (none)         Run all exact checks (full verification including B = 3^13 & tower).
  --negative     Alias for --mutate 1 (must exit 1).
  --mutate N     Inject deliberate single mutation N in {1, 2, 3} (must exit 1):
                   1: perturb c_20 expected value (+1)
                   2: perturb Q_3(sigma)^20 term count check (25 -> 24)
                   3: perturb B = 3^13 balance break check (2 -> 1)
  --skip-b       Skip the B = 3^13 block and tower (fast prefix replay).
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 62          # 381,520,424,476,945,831,628,649,898,809
MOD_D = 3 ** 59          # 14,130,386,091,738,734,504,764,811,067
MOD_PREV = 3 ** 61       # 127,173,474,825,648,610,542,883,299,603
MOD_CHK = 3 ** 65        # 10,301,051,460,877,537,453,973,547,267,843
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 13              # 1,594,323 (PB_quad == PB_direct mod 3^65; balance breaks at 2*3^64)
B_SUB = 3 ** 7           # 2,187 (exact sub-block polynomial degree 9 mod 3^65)
B_SUB_DEG = 9            # (B_SUB)^10 = 3^70 == 0 mod 3^65
N_SERIES = 120
N_DIRECT_BASE = 368

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})", flush=True)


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
    num = 1
    den = 1
    for i in range(1, j + 1):
        num *= j + i
        den *= i
    return num // (den * (j + 1))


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


def subblock_params(B_val, b_sub, deg, mod):
    m_blocks = B_val // b_sub
    binom = [[0] * (deg + 1) for _ in range(deg + 1)]
    for n in range(deg + 1):
        binom[n][0] = 1
        for k in range(1, n + 1):
            binom[n][k] = binom[n - 1][k - 1] + binom[n - 1][k]

    def trunc_mul(a, b):
        out = [0] * (deg + 1)
        for i in range(deg + 1):
            ai = a[i]
            if ai:
                for j in range(deg + 1 - i):
                    out[i + j] = (out[i + j] + ai * b[j]) % mod
        return out

    def shift_poly(p, c):
        out = [0] * (deg + 1)
        cpow = [1] * (deg + 1)
        for r in range(1, deg + 1):
            cpow[r] = (cpow[r - 1] * c) % mod
        for k in range(deg + 1):
            pk = p[k]
            for j in range(k + 1):
                out[j] = (out[j] + pk * binom[k][j] * cpow[k - j]) % mod
        return out

    f0 = [1] + [0] * deg
    for j in range(1, b_sub):
        if j % 3 == 0:
            continue
        for d in range(deg, 0, -1):
            f0[d] = (f0[d] * j + f0[d - 1]) % mod
        f0[0] = (f0[0] * j) % mod

    g0 = [1] + [0] * deg
    for r in range(m_blocks):
        g0 = trunc_mul(g0, shift_poly(f0, (r * b_sub) % mod))
    p0 = g0[0]
    inv_p0 = pow(p0, -1, mod)
    s1 = (g0[1] * inv_p0) % mod
    e2 = (g0[2] * inv_p0) % mod

    pb_direct = 1
    for r in range(m_blocks, 2 * m_blocks):
        pb_direct = (pb_direct * shift_poly(f0, (r * b_sub) % mod)[0]) % mod
    pb_quad = (p0 * (1 + B_val * s1 + B_val * B_val * e2)) % mod
    return p0, s1, e2, pb_direct, pb_quad


def parse_args(argv):
    skip_b = False
    mutate = 0
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--skip-b":
            skip_b = True
            i += 1
        elif arg == "--negative":
            mutate = 1
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                print("ERROR: --mutate requires argument in {1, 2, 3}", file=sys.stderr)
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        else:
            print(f"ERROR: unknown argument: {arg}", file=sys.stderr)
            sys.exit(2)
    return skip_b, mutate


def main():
    skip_b, mutate = parse_args(sys.argv[1:])

    check("MOD_Y", MOD_Y, 381520424476945831628649898809)
    check("MOD_D", MOD_D, 14130386091738734504764811067)
    check("MOD_PREV", MOD_PREV, 127173474825648610542883299603)
    check("MOD_CHK", MOD_CHK, 10301051460877537453973547267843)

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

    check("T_div_27_exact", all(T[k] % 27 == 0 for k in range(2, N_SERIES + 1)), True)

    expected_T = {
        56: 165726750458664170117611981650,
        57: 280514331302665247946442175256,
        58: 172704718899028977280458801930,
        59: 4710128697246244834921603689,
        60: 155434247009126079552412921737,
        61: 169564633100864814057177732804,
        62: 254346949651297221085766599206,
        63: 0,
        64: 0,
    }
    expected_q = {
        56: 3069013897382669816992814475,
        57: 5194709838938245332341521764,
        58: 3198235535167203282971459295,
        59: 7152417651373927341917990787,
        60: 9943605027519850207056718899,
        61: 3140085798164163223281069126,
        62: 4710128697246244834921603689,
        63: 0,
        64: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 24):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c18_mod_D", cm[18], 6293093760106779793160002734)
    check("c19_mod_D", cm[19], 9769155816510730027985548392)
    exp_c20 = 9420257394492489669843207378 + (1 if mutate == 1 else 0)
    check("c20_mod_D", cm[20], exp_c20)
    check("v3_C19", v3(catalan(19)), 1)
    check("v3_C20", v3(catalan(20)), 1)
    check("c20_v3", v3(cm[20]), 58)
    check("c20_u3", (cm[20] // (3 ** 58)) % 3, 2)
    check("c20_u9", (cm[20] // (3 ** 58)) % 9, 2)
    check("c20_u27", (cm[20] // (3 ** 58)) % 27, 2)
    check("c21_mod_D", cm[21], 0)
    check("c22_mod_D", cm[22], 0)
    check("c23_mod_D", cm[23], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    check("y_minus_gamma_div_27_exact", all(((y[k] - gamma[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)), True)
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
    check("nonadecic_only_mismatches", len(mm_non), 42)
    check("nonadecic_only_first", mm_non[0], 40)
    check("mm_non_split", (sum(k % 3 == 0 for k in mm_non), sum(k % 3 == 1 for k in mm_non), sum(k % 3 == 2 for k in mm_non)), (12, 18, 12))
    print(f"[PARTIAL: series_and_mismatches] passed={PASSED} failed={FAILED}", flush=True)

    # Frobenius factorization: Q_3(sigma)^20 = Q_3(sigma^9)^2 * Q_3(sigma)^2 mod 3
    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_20 = poly_pow_dict(Q3, 20, 3)
    Q3_2 = poly_pow_dict(Q3, 2, 3)
    Q3_9_2 = {9 * k: v for k, v in Q3_2.items()}
    Q3_frob = poly_mul_dict(Q3_9_2, Q3_2, 3)
    check("Q3_frob_eq", sorted(Q3_20.items()), sorted(Q3_frob.items()))
    terms3 = sorted((k, v) for k, v in Q3_20.items() if k < N_SERIES)
    expected_Q3_20 = [
        (40, 1), (41, 1), (42, 2), (43, 2), (44, 1),
        (49, 1), (50, 1), (51, 2), (52, 2), (53, 1),
        (58, 2), (59, 2), (60, 1), (61, 1), (62, 2),
        (67, 2), (68, 2), (69, 1), (70, 1), (71, 2),
        (76, 1), (77, 1), (78, 2), (79, 2), (80, 1),
    ]
    check("Q3_20_terms", terms3, expected_Q3_20)
    exp_q3_count = 24 if mutate == 2 else 25
    check("Q3_20_count", len(terms3), exp_q3_count)
    check("Q3_20_max_shift", max(k for k, _ in terms3), 80)
    check("Q3_20_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (5, 10, 10))
    check("Q3_20_res_counts", {1: sum(v == 1 for _, v in terms3), 2: sum(v == 2 for _, v in terms3)}, {1: 13, 2: 12})
    print(f"[PARTIAL: frobenius] passed={PASSED} failed={FAILED}", flush=True)

    # Independent direct Hensel check for base block k = 366, 367, 368
    S_base = hensel_S_mod(N_DIRECT_BASE, MOD_Y)
    A_base = [0] * (N_DIRECT_BASE + 1)
    A_base[0] = 1
    A_base[1] = INV2
    for k in range(2, N_DIRECT_BASE + 1):
        A_base[k] = (pow(3, k - 1, MOD_Y) * S_base[k] * INV2) % MOD_Y
    y_base = [0] * (N_DIRECT_BASE + 1)
    y_base[0] = 1
    for k in range(1, N_DIRECT_BASE + 1):
        conv = sum(y_base[i] * y_base[k - i] for i in range(1, k)) % MOD_Y
        y_base[k] = ((A_base[k] - conv) * INV2) % MOD_Y
    check("y_366_direct", y_base[366], 318175888307011812038083092597)
    check("y_367_direct", y_base[367], 241080020271988287572096912394)
    check("y_368_direct", y_base[368], 159928506585361732640786763804)
    print(f"[PARTIAL: direct_base_block] passed={PASSED} failed={FAILED}", flush=True)

    if skip_b:
        print(f"passed={PASSED} failed={FAILED} SKIPPED_B=1")
        sys.exit(0 if FAILED == 0 else 1)

    # Fast exact sub-block B = 3^13 parameters modulo 3^65
    P0, S1, e2, PB_direct, PB_quad = subblock_params(B, B_SUB, B_SUB_DEG, MOD_CHK)
    check("B13_P0_mod_3p62", P0 % MOD_Y, 6397095241543078276052394563)
    check("B13_BS1_mod_3p62", (B * S1) % MOD_Y, 376004774196913564643969565693)
    check("B13_B2e2_mod_3p62", (B * B * e2) % MOD_Y, 376004774196913564643969565693)
    exp_bal = (1 if mutate == 3 else 2) * (3 ** 64)
    check("B13_quad_balance_mod_3p65", (B * S1 - B * B * e2) % MOD_CHK, exp_bal)
    check("B13_PB_direct_eq_quad_mod_3p65", PB_direct, PB_quad)
    print(f"[PARTIAL: b13_balance] passed={PASSED} failed={FAILED}", flush=True)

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
        extra = max(3, vd0)
        mod_w = MOD_Y * (3 ** extra)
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

    check("y_366", eval_yk_fast(366), 318175888307011812038083092597)
    check("y_367", eval_yk_fast(367), 241080020271988287572096912394)
    check("y_368", eval_yk_fast(368), 159928506585361732640786763804)

    expected_tower = {
        45: (124033389027484447319602230477, 317148665614580485551387981726),
        46: (9420257394492489669843207378, 193115276587096038231785751249),
        47: (353259652293468362619120276675, 183695019192603548561942543871),
        48: (84782316550432407028588866402, 211955791376081017571472166005),
        49: (127173474825648610542883299603, 127173474825648610542883299603),
        50: (0, 0),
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
