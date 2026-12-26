#!/usr/bin/env python3
"""Read-only exact verifier for MOD92709463147897837085761925410587-HENICOSIC (3^67).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 67          # 92,709,463,147,897,837,085,761,925,410,587
MOD_D = 3 ** 64          # 3,433,683,820,292,512,484,657,849,089,281
MOD_PREV = 3 ** 66       # 30,903,154,382,632,612,361,920,641,803,529
MOD_CHK = 3 ** 70        # 2,503,155,504,993,241,601,315,571,986,085,849
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 14              # 4,782,969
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
        return 999  # Sentinel for zero modulo the working modulus.
    n = abs(n)
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
    return c


def catalan(j):
    return math.comb(2 * j, j) // (j + 1)


def hensel_quartic_mod(N, mod):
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
    return S, (c3, c2, c1, c0), (P, R, p0, r0, rho)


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
    mutate = None
    skip_b = False
    args = sys.argv[1:]
    idx = 0
    while idx < len(args):
        if args[idx] == "--mutate" and idx + 1 < len(args) and args[idx + 1] in ("1", "2", "3"):
            mutate = args[idx + 1]
            idx += 2
        elif args[idx] == "--skip-b":
            skip_b = True
            idx += 1
        else:
            print(f"ERROR: unknown or invalid argument: {args[idx]}", file=sys.stderr)
            sys.exit(2)

    check("MOD_Y", MOD_Y, 92709463147897837085761925410587)
    check("MOD_D", MOD_D, 3433683820292512484657849089281)
    check("MOD_PREV", MOD_PREV, 30903154382632612361920641803529)
    check("MOD_CHK", MOD_CHK, 2503155504993241601315571986085849)

    S, (c3, c2, c1, c0), (P, R, p0, r0, rho) = hensel_quartic_mod(N_SERIES, MOD_Y)

    # Verify quartic factorization (t^2 - P t + R)(t^2 + p0 t + r0) = t^4 + c3 t^3 + c2 t^2 + c1 t + c0
    check("sys_p0_minus_P_eq_c3", all((p0[k] - P[k] - c3[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)), True)
    p0P = poly_mul(p0, P, N_SERIES, MOD_Y)
    check("sys_R_plus_r0_minus_p0P_eq_c2", all((R[k] + r0[k] - p0P[k] - c2[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)), True)
    p0R = poly_mul(p0, R, N_SERIES, MOD_Y)
    r0P = poly_mul(r0, P, N_SERIES, MOD_Y)
    check("sys_p0R_minus_r0P_eq_c1", all((p0R[k] - r0P[k] - c1[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)), True)
    r0R = poly_mul(r0, R, N_SERIES, MOD_Y)
    check("sys_r0R_eq_c0", all((r0R[k] - c0[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)), True)
    rho2 = poly_mul(rho, rho, N_SERIES, MOD_Y)
    check("sys_rho_sq_eq_R", all((rho2[k] - R[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)), True)
    check("sys_4S_eq_P_plus_2rho", all((4 * S[k] - (P[k] + 2 * rho[k])) % MOD_Y == 0 for k in range(N_SERIES + 1)), True)

    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    check("T_div27_all_k", all(T[k] % 27 == 0 for k in range(N_SERIES)), True)
    check("54q_eq_T_all_k", all((54 * q[k] - T[k]) % MOD_Y == 0 for k in range(N_SERIES)), True)

    if mutate == "1":
        q[66] = (q[66] + 1) % MOD_D

    expected_T = {
        62: 24671654116175830445319360122982,
        63: 6104326791631133306058398380944,
        64: 13734735281170049938631396357124,
        65: 27469470562340099877262792714248,
        66: 20602102921755074907947094535686,
        67: 0,
        68: 0,
        69: 0,
    }
    expected_q = {
        62: 456882483632885748987395557833,
        63: 113043088733909876038118488536,
        64: 254346949651297221085766599206,
        65: 508693899302594442171533198412,
        66: 381520424476945831628649898809,
        67: 0,
        68: 0,
        69: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 25):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    if mutate == "2":
        cm[21] = (cm[21] + 1) % MOD_D

    check("c20_mod_D", cm[20], 1267024619559239860593911392341)
    check("c21_mod_D", cm[21], 3179336870641215263572082490075)
    check("v3_C20", v3(catalan(20)), 1)
    check("v3_C21", v3(catalan(21)), 1)
    check("c21_v3", v3(cm[21]), 61)
    check("c21_u3", (cm[21] // (3 ** 61)) % 3, 1)
    check("c21_u9", (cm[21] // (3 ** 61)) % 9, 7)
    check("c21_u27", (cm[21] // (3 ** 61)) % 27, 25)
    check("c22_mod_D", cm[22], 0)
    check("c23_mod_D", cm[23], 0)
    check("c24_mod_D", cm[24], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    check("yg_div27_all_k", all((y[k] - gamma[k]) % 27 == 0 for k in range(N_SERIES)), True)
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
    check("icosic_only_mismatches", len(mm_ico), 74)
    check("icosic_only_first", mm_ico[0], 42)
    check("icosic_only_last", mm_ico[-1], 119)
    check("mm_ico_split", (sum(k % 3 == 0 for k in mm_ico), sum(k % 3 == 1 for k in mm_ico), sum(k % 3 == 2 for k in mm_ico)), (24, 25, 25))
    sub61 = [k for k in mm_ico if v3((d_direct[k] - d_ico[k]) % MOD_D) == 61]
    sub62 = [k for k in mm_ico if v3((d_direct[k] - d_ico[k]) % MOD_D) == 62]
    sub63 = [k for k in mm_ico if v3((d_direct[k] - d_ico[k]) % MOD_D) == 63]
    check("mm_ico_v61", (len(sub61), (sum(k % 3 == 0 for k in sub61), sum(k % 3 == 1 for k in sub61), sum(k % 3 == 2 for k in sub61))), (54, (18, 18, 18)))
    check("mm_ico_v62", (len(sub62), (sum(k % 3 == 0 for k in sub62), sum(k % 3 == 1 for k in sub62), sum(k % 3 == 2 for k in sub62))), (12, (4, 4, 4)))
    check("mm_ico_v63", (len(sub63), (sum(k % 3 == 0 for k in sub63), sum(k % 3 == 1 for k in sub63), sum(k % 3 == 2 for k in sub63))), (8, (2, 3, 3)))

    # Mod-27 support of Q_27(sigma)^21 and verification of the sigma^5 * Q_3^20 on-3Z cancellation
    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    Q3_20 = poly_pow_dict(Q3, 20, 3)
    s5_Q3_20_on3 = sorted(k + 5 for k, v in Q3_20.items() if v != 0 and (k + 5) % 3 == 0)
    check("s5_Q3_20_on3_contains_45", 45 in s5_Q3_20_on3, True)
    check("s5_Q3_20_coeff_45", Q3_20.get(40, 0), 1)

    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_terms", sorted(Q27.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_21 = poly_pow_dict(Q27, 21, 27)
    if mutate == "3":
        Q27_21[45] = 9
    terms27 = sorted((k, v) for k, v in Q27_21.items() if k < N_SERIES)
    expected_Q27_21 = [
        (42, 1), (43, 15), (44, 18), (45, 26), (46, 18), (47, 15), (48, 23),
        (49, 18), (50, 18), (51, 7), (52, 15), (53, 18), (54, 11), (55, 9),
        (56, 15), (57, 14), (58, 9), (59, 9), (60, 14), (61, 21), (63, 1),
        (64, 9), (65, 21), (66, 22), (67, 18), (68, 9), (69, 23), (70, 12),
        (71, 18), (72, 16), (74, 12), (75, 16), (76, 18), (78, 22), (79, 15),
        (81, 26), (83, 15), (84, 17), (85, 18),
    ]
    check("Q27_21_terms", terms27, expected_Q27_21)
    check("Q27_21_count", len(terms27), 39)
    check("Q27_21_split", (sum(k % 3 == 0 for k, _ in terms27), sum(k % 3 == 1 for k, _ in terms27), sum(k % 3 == 2 for k, _ in terms27)), (15, 13, 11))
    u0 = [(k, v) for k, v in terms27 if v3(v) == 0]
    u1 = [(k, v) for k, v in terms27 if v3(v) == 1]
    u2 = [(k, v) for k, v in terms27 if v3(v) == 2]
    check("Q27_21_v0_split", (len(u0), (sum(k % 3 == 0 for k, _ in u0), sum(k % 3 == 1 for k, _ in u0), sum(k % 3 == 2 for k, _ in u0))), (15, (15, 0, 0)))
    check("Q27_21_v1_split", (len(u1), (sum(k % 3 == 0 for k, _ in u1), sum(k % 3 == 1 for k, _ in u1), sum(k % 3 == 2 for k, _ in u1))), (10, (0, 5, 5)))
    check("Q27_21_v2_split", (len(u2), (sum(k % 3 == 0 for k, _ in u2), sum(k % 3 == 1 for k, _ in u2), sum(k % 3 == 2 for k, _ in u2))), (14, (0, 8, 6)))

    if skip_b:
        print(f"SKIP_B passed={PASSED} failed={FAILED}")
        sys.exit(0 if FAILED == 0 else 1)

    # Block size B = 3^14 parameters mod 3^67 (note: ceiling mod 3^72 not re-checked here)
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
    check("B14_P0_mod_3p67", P0 % MOD_Y, 77283622468722871294768117796381)
    check("B14_BS1_mod_3p67", (B * S1) % MOD_Y, 51356334746826816061281367345083)
    check("B14_B2e2_mod_3p67", (B * B * e2) % MOD_Y, 51356334746826816061281367345083)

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

    check("y_366", eval_yk_fast(366), 23972442205877653373014376818755)
    check("y_367", eval_yk_fast(367), 10923651905626471573174294079046)
    check("y_368", eval_yk_fast(368), 67307523214527828099283168954188)

    expected_tower = {
        52: (6867367640585024969315698178562, 48071573484095174785209887249934),
        53: (72107360226142762177814830874901, 41204205843510149815894189071372),
        54: (61806308765265224723841283607058, 61806308765265224723841283607058),
        55: (0, 0),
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
