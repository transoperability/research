#!/usr/bin/env python3
"""Read-only exact verifier for MOD834385168331080533771857328695283-DOCOSIC (3^69).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI options:
  (none)          Run full verification suite (including B = 3^14 block checks).
  --skip-b        Skip the B = 3^14 block loop and evaluator calls (fast check).
  --mutate {1,2,3}  Inject a single known mutation and exit 1 on failure:
                      1 = perturb expected c22_mod_D by +1
                      2 = perturb expected Q9_22 residue at k=89 from 3 to 6
                      3 = perturb expected B14_BS1_minus_B2e2_mod_3p72 by +1 (auto-uses --skip-b check? No, runs full B block!)
Unknown arguments exit with code 2.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 69          # 834,385,168,331,080,533,771,857,328,695,283
MOD_D = 3 ** 66          # 30,903,154,382,632,612,361,920,641,803,529
MOD_PREV = 3 ** 68       # 278,128,389,443,693,511,257,285,776,231,761
MOD_CHK = 3 ** 72        # 22,528,399,544,939,174,411,840,147,874,772,641
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 14              # 4,782,969 (computed at r=14: B S1 - B^2 e2 = 11*3^69 mod 3^72)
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


def hensel_system_mod(N, mod):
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
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]
    return S, (c3, c2, c1, c0, p0, r0, P, R, rho)


def hensel_S_mod(N, mod):
    return hensel_system_mod(N, mod)[0]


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
    mutate = None
    skip_b = False
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--skip-b":
            skip_b = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                sys.stderr.write("ERROR: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        else:
            sys.stderr.write(f"ERROR: unknown argument: {arg}\n")
            sys.exit(2)
    return mutate, skip_b


def main():
    mutate, skip_b = parse_args(sys.argv[1:])

    check("MOD_Y", MOD_Y, 834385168331080533771857328695283)
    check("MOD_D", MOD_D, 30903154382632612361920641803529)
    check("MOD_PREV", MOD_PREV, 278128389443693511257285776231761)
    check("MOD_CHK", MOD_CHK, 22528399544939174411840147874772641)

    S, (c3, c2, c1, c0, p0, r0, P, R, rho) = hensel_system_mod(N_SERIES, MOD_Y)

    # Verify the quartic factorization system explicitly on 0 <= k <= N_SERIES
    r0R = poly_mul(r0, R, N_SERIES, MOD_Y)
    p0R = poly_mul(p0, R, N_SERIES, MOD_Y)
    r0P = poly_mul(r0, P, N_SERIES, MOD_Y)
    p0P = poly_mul(p0, P, N_SERIES, MOD_Y)
    rho2 = poly_mul(rho, rho, N_SERIES, MOD_Y)
    check("sys_r0R_eq_c0", all(r0R[k] == c0[k] for k in range(N_SERIES + 1)), True)
    check("sys_p0R_minus_r0P_eq_c1", all((p0R[k] - r0P[k]) % MOD_Y == c1[k] for k in range(N_SERIES + 1)), True)
    check("sys_R_plus_r0_minus_p0P_eq_c2", all((R[k] + r0[k] - p0P[k]) % MOD_Y == c2[k] for k in range(N_SERIES + 1)), True)
    check("sys_p0_minus_P_eq_c3", all((p0[k] - P[k]) % MOD_Y == c3[k] for k in range(N_SERIES + 1)), True)
    check("sys_rho2_eq_R", all(rho2[k] == R[k] for k in range(N_SERIES + 1)), True)

    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    # Verify divisibility prerequisites for k < N_SERIES
    check("T_div27_all_k", all(T[k] % 27 == 0 for k in range(N_SERIES)), True)
    check("54q_eq_T_all_k", all((54 * q[k] - T[k]) % MOD_Y == 0 for k in range(N_SERIES)), True)

    expected_T = {
        64: 199153661576965724110155247178298,
        65: 769145175745522796563358195998944,
        66: 298730492365448586165232870767447,
        67: 92709463147897837085761925410587,
        68: 463547315739489185428809627052935,
        69: 278128389443693511257285776231761,
        70: 0,
        71: 0,
    }
    expected_q = {
        64: 3688030769943809705743615688487,
        65: 14243429180472644380802929555536,
        66: 20983623346232020739575744434495,
        67: 17168419101462562423289245446405,
        68: 24035786742047587392604943624967,
        69: 20602102921755074907947094535686,
        70: 0,
        71: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 26):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    exp_c22 = 24035786742047587392604943624967 + (1 if mutate == 1 else 0)
    check("c21_mod_D", cm[21], 20347755972103777686861327936480)
    check("c22_mod_D", cm[22], exp_c22)
    check("v3_C21", v3(catalan(21)), 1)
    check("v3_C22", v3(catalan(22)), 1)
    check("c22_v3", v3(cm[22]), 64)
    check("c22_u3", (cm[22] // (3 ** 64)) % 3, 1)
    check("c22_u9", (cm[22] // (3 ** 64)) % 9, 7)
    check("c23_mod_D", cm[23], 0)
    check("c24_mod_D", cm[24], 0)
    check("c25_mod_D", cm[25], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    check("yg_div27_all_k", all(((y[k] - gamma[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)), True)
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
    check("hen_only_mismatches", len(mm_hen), 55)
    check("hen_only_first", mm_hen[0], 44)
    check("hen_only_last", mm_hen[-1], 117)
    check("mm_hen_split", (sum(k % 3 == 0 for k in mm_hen), sum(k % 3 == 1 for k in mm_hen), sum(k % 3 == 2 for k in mm_hen)), (22, 12, 21))
    sub64 = [k for k in mm_hen if v3((d_direct[k] - d_hen[k]) % MOD_D) == 64]
    sub65 = [k for k in mm_hen if v3((d_direct[k] - d_hen[k]) % MOD_D) == 65]
    check("mm_hen_v64", (len(sub64), (sum(k % 3 == 0 for k in sub64), sum(k % 3 == 1 for k in sub64), sum(k % 3 == 2 for k in sub64))), (31, (18, 0, 13)))
    check("mm_hen_v65", (len(sub65), (sum(k % 3 == 0 for k in sub65), sum(k % 3 == 1 for k in sub65), sum(k % 3 == 2 for k in sub65))), (24, (4, 12, 8)))

    # Mod-9 support of Q_9(sigma)^22
    Q9 = {k: q[k] % 9 for k in range(2, N_SERIES) if q[k] % 9 != 0}
    check("Q9_terms", sorted(Q9.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_22 = poly_pow_dict(Q9, 22, 9)
    terms9 = sorted((k, v) for k, v in Q9_22.items() if k < N_SERIES)
    expected_Q9_22 = [
        (44, 1), (45, 8), (46, 5), (47, 8), (48, 7), (49, 4), (50, 2), (51, 4),
        (52, 1), (53, 1), (54, 2), (55, 8), (56, 2), (57, 4), (58, 1), (59, 2),
        (60, 4), (61, 1), (62, 8), (63, 4), (64, 7), (65, 1), (66, 2), (67, 5),
        (68, 7), (69, 5), (70, 8), (71, 2), (72, 4), (73, 7), (74, 7), (75, 5),
        (76, 8), (77, 1), (78, 2), (79, 5), (80, 1), (81, 5), (82, 2), (83, 8),
        (84, 7), (85, 4), (86, 5), (87, 1), (88, 7), (89, 6 if mutate == 2 else 3),
    ]
    check("Q9_22_terms", terms9, expected_Q9_22)
    check("Q9_22_count", len(terms9), 46)
    check("Q9_22_split", (sum(k % 3 == 0 for k, _ in terms9), sum(k % 3 == 1 for k, _ in terms9), sum(k % 3 == 2 for k, _ in terms9)), (15, 15, 16))
    u0 = [(k, v) for k, v in terms9 if v3(v) == 0]
    u1 = [(k, v) for k, v in terms9 if v3(v) == 1]
    check("Q9_22_v0_split", (len(u0), (sum(k % 3 == 0 for k, _ in u0), sum(k % 3 == 1 for k, _ in u0), sum(k % 3 == 2 for k, _ in u0))), (45, (15, 15, 15)))
    check("Q9_22_v1_split", (len(u1), (sum(k % 3 == 0 for k, _ in u1), sum(k % 3 == 1 for k, _ in u1), sum(k % 3 == 2 for k, _ in u1))), (1, (0, 0, 1)))

    # Mod-27 support of Q_27(sigma)^22 (resolving Open Question 2 from v1.0.0)
    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_terms", sorted(Q27.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_22 = poly_pow_dict(Q27, 22, 27)
    terms27 = sorted((k, v) for k, v in Q27_22.items() if k < N_SERIES)
    v0_27 = [(k, v) for k, v in terms27 if v3(v) == 0]
    v1_27 = [(k, v) for k, v in terms27 if v3(v) == 1]
    v2_27 = [(k, v) for k, v in terms27 if v3(v) == 2]
    check("Q27_22_count", len(terms27), 46)
    check("Q27_22_v0_split", (len(v0_27), (sum(k % 3 == 0 for k, _ in v0_27), sum(k % 3 == 1 for k, _ in v0_27), sum(k % 3 == 2 for k, _ in v0_27))), (45, (15, 15, 15)))
    check("Q27_22_v1", v1_27, [(89, 12)])
    check("Q27_22_v2", v2_27, [])

    # Direct power-series verification of base block m = 122 (k = 366, 367, 368)
    N_BASE = 368
    S_b = hensel_S_mod(N_BASE, MOD_Y)
    A_b = [0] * (N_BASE + 1)
    A_b[0] = 1
    A_b[1] = INV2
    for k in range(2, N_BASE + 1):
        A_b[k] = (pow(3, k - 1, MOD_Y) * S_b[k] * INV2) % MOD_Y
    y_b = [0] * (N_BASE + 1)
    y_b[0] = 1
    for k in range(1, N_BASE + 1):
        conv = sum(y_b[i] * y_b[k - i] for i in range(1, k)) % MOD_Y
        y_b[k] = ((A_b[k] - conv) * INV2) % MOD_Y
    check("y_366_direct", y_b[366], 394810294797469001716062078461103)
    check("y_367_direct", y_b[367], 381761504497217819916221995721394)
    check("y_368_direct", y_b[368], 438145375806119176442330870596536)

    if skip_b:
        print(f"SKIP_B passed={PASSED} failed={FAILED}")
        sys.exit(0 if FAILED == 0 else 1)

    # Block size B = 3^14 evaluated mod 3^72 (BS1 - B^2 e2 = 11*3^69 mod 3^72)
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
    check("B14_P0_mod_3p69", P0 % MOD_Y, 355412011912416382552053894028142)
    check("B14_BS1_mod_3p69", (B * S1) % MOD_Y, 422194187338418164404329068987431)
    check("B14_B2e2_mod_3p69", (B * B * e2) % MOD_Y, 422194187338418164404329068987431)
    exp_defect = 9178236851641885871490430615648113 + (1 if mutate == 3 else 0)
    check("B14_BS1_minus_B2e2_mod_3p72", (B * S1 - B * B * e2) % MOD_CHK, exp_defect)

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

    check("y_366", eval_yk_fast(366), 394810294797469001716062078461103)
    check("y_367", eval_yk_fast(367), 381761504497217819916221995721394)
    check("y_368", eval_yk_fast(368), 438145375806119176442330870596536)

    expected_tower = {
        54: (61806308765265224723841283607058, 432644161356856573066888985249406),
        55: (648966242035284859600333477874109, 370837852591591348343047701642348),
        56: (556256778887387022514571552463522, 556256778887387022514571552463522),
        57: (0, 0),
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
