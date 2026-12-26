#!/usr/bin/env python3
"""
Read-only, pure-stdlib verifier for:
  "The First Triacosic Level Modulo 3^91: Activation of Q_3(sigma)^30,
   Full Closure of Q_81(sigma)^29, and the v_3 = 6 Jump of Q_2187(sigma)^28"

Zero floating-point operations, zero assertions, zero eval/exec, zero writes.
Standard library only: math, sys. Python 3.9+.
"""

import math
import sys

MOD_Y = 3 ** 91
MOD_D = 3 ** 88
MOD_CHK = 3 ** 94
MOD_CHK2 = 3 ** 95
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)


def v3(x):
    if x == 0:
        return 999
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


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
        s1 = (
            sum(p0[i] * R[k - i] for i in range(k))
            - sum(r0[i] * P[k - i] for i in range(k + 1))
        ) % mod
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
    out[0] = 1
    num = 1
    den = 1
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
    d = (96 // r_start) + 1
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
        v1, v2 = f1[0], f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1, iv2 = pow(v1, -1, mod), pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
        levels[k + 1] = (3 * Bk, P0, F[:])
    return levels


def main():
    passed = 0
    failed = 0

    def check(label, cond):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {label}")

    # 1. Exact moduli
    check("MOD_Y_exact", MOD_Y == 26183890704263137277674192438430182020124347)
    check("MOD_D_exact", MOD_D == 969773729787523602876821942164080815560161)

    # 2. Hensel series S, T, q
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        check(f"T_{k}_div_27", T[k] % 27 == 0)
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    # Spot-check boundary T_k and q_k for k = 81..92
    expected_T = {
        81: 2374548844541467258072876771965547675960065,
        82: 26159945673898013238096986958376747925912985,
        83: 17981387524743424609171470771237147303054453,
        84: 12986188134685604130704438682312423760628658,
        85: 2095190156948353463005479504675483243494175,
        86: 20580753598824112016608110105926603974665639,
        87: 14546605946812854043152329132461212233402415,
        88: 9051221478016886960183671460198087611894836,
        89: 6788416108512665220137753595148565708921127,
        90: 8727963568087712425891397479476727340041449,
        91: 8727963568087712425891397479476727340041449,
        92: 0,
    }
    expected_q = {
        81: 528859991644529713624945726118439438816378,
        82: 969330303299280565106873692533461665667358,
        83: 817875522759380775682327096475320913392200,
        84: 240484965457140817235267383005785625196827,
        85: 523686682615027606308882813761216023400343,
        86: 866011931538652764708931528599199740644259,
        87: 754268456501407246681972621683173967657903,
        88: 167615212555868277040438360374038659479534,
        89: 610598274310663009218739741362569402389731,
        90: 646515819858349068584547961442720543706774,
        91: 646515819858349068584547961442720543706774,
        92: 0,
    }
    for k in range(81, 93):
        check(f"T_{k}_eq", T[k] == expected_T[k])
        check(f"q_{k}_eq", q[k] == expected_q[k])

    # 3. Catalan coefficients m = 27..32
    c = {}
    for m in range(1, 35):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D
    check("c_27_eq", c[27] == 627333518441020619869749607051492133529222 and v3(c[27]) == 78)
    check("c_28_eq", c[28] == 703274410353457903137923914161971729985558 and v3(c[28]) == 81)
    check("c_29_eq", c[29] == 203532758103554336406246580454189800796577 and v3(c[29]) == 84)
    check("c_30_eq", c[30] == 323257909929174534292273980721360271853387 and v3(c[30]) == 87)
    check("c_30_is_3p87", c[30] == 3 ** 87)
    check("c_31_32_zero", c[31] == 0 and c[32] == 0)

    # 4. Layers Q_3^30, Q_81^29, Q_2187^28
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    P30 = poly_pow_dict(Q_dict, 30, 3)
    s30 = sorted(P30.items())
    check("Q3_30_exact", s30 == [(60, 1), (63, 2), (66, 2), (87, 2), (90, 1), (93, 1), (114, 2), (117, 1)])
    check("Q3_30_split", tuple(sum(1 for k, _ in s30 if k % 3 == r) for r in (0, 1, 2)) == (8, 0, 0))

    P29 = poly_pow_dict(Q_dict, 29, 81)
    s29 = sorted(P29.items())
    check("Q81_29_count_span", len(s29) == 61 and s29[0][0] == 58 and s29[-1][0] == 118)
    check("Q81_29_split", tuple(sum(1 for k, _ in s29 if k % 3 == r) for r in (0, 1, 2)) == (20, 21, 20))
    check("Q81_29_v3_counts", tuple(sum(1 for _, v in s29 if v3(v) == e) for e in range(4)) == (15, 13, 25, 8))
    check(
        "Q81_29_v3_3_entries",
        sorted(k for k, v in s29 if v3(v) == 3) == [66, 73, 76, 80, 83, 94, 98, 101],
    )

    P28 = poly_pow_dict(Q_dict, 28, 2187)
    s28 = sorted(P28.items())
    check("Q2187_28_count_span", len(s28) == 62 and s28[0][0] == 56 and s28[-1][0] == 117)
    check("Q2187_28_split", tuple(sum(1 for k, _ in s28 if k % 3 == r) for r in (0, 1, 2)) == (21, 20, 21))
    check(
        "Q2187_28_v3_counts",
        tuple(sum(1 for _, v in s28 if v3(v) == e) for e in range(7)) == (9, 9, 34, 5, 4, 0, 1),
    )
    check("Q2187_28_v3_6_entry", sorted(k for k, v in s28 if v3(v) == 6) == [117])

    # 5. Truncation diffs on 0..119
    def build_d(m_max):
        d = [0] * N_SERIES
        g_inv2 = pow_gamma_series(-1, N_SERIES, MOD_D)
        g_inv2_sq = poly_mul(g_inv2, g_inv2, N_SERIES - 1, MOD_D)
        Q_list = [q[k] % MOD_D if k >= 2 else 0 for k in range(N_SERIES)]
        Q_pow = [1] + [0] * (N_SERIES - 1)
        g_pow = g_inv2[:]
        for m in range(1, m_max + 1):
            Q_pow = poly_mul(Q_pow, Q_list, N_SERIES - 1, MOD_D)
            if m > 1:
                g_pow = poly_mul(g_pow, g_inv2_sq, N_SERIES - 1, MOD_D)
            if c[m] == 0:
                continue
            term = poly_mul(Q_pow, g_pow, N_SERIES - 1, MOD_D)
            cm = c[m]
            for k in range(N_SERIES):
                d[k] = (d[k] + cm * term[k]) % MOD_D
        return d

    d_full = build_d(32)
    d_30 = build_d(30)
    d_29 = build_d(29)
    d_28 = build_d(28)
    d_27 = build_d(27)

    check("trunc_omit31_0", all((d_full[k] - d_30[k]) % MOD_D == 0 for k in range(N_SERIES)))

    diff30 = [(d_full[k] - d_29[k]) % MOD_D for k in range(N_SERIES)]
    nz30 = [k for k, v in enumerate(diff30) if v != 0]
    check("trunc_omit30_count_span", len(nz30) == 42 and min(nz30) == 60 and max(nz30) == 119)
    check("trunc_omit30_split", tuple(sum(1 for k in nz30 if k % 3 == r) for r in (0, 1, 2)) == (14, 14, 14))
    check("trunc_omit30_all_v87", all(v3(diff30[k]) == 87 for k in nz30))

    diff29 = [(d_full[k] - d_28[k]) % MOD_D for k in range(N_SERIES)]
    nz29 = [k for k, v in enumerate(diff29) if v != 0]
    check("trunc_omit29_count_span", len(nz29) == 62 and min(nz29) == 58 and max(nz29) == 119)
    check("trunc_omit29_split", tuple(sum(1 for k in nz29 if k % 3 == r) for r in (0, 1, 2)) == (20, 21, 21))

    diff28 = [(d_full[k] - d_27[k]) % MOD_D for k in range(N_SERIES)]
    nz28 = [k for k, v in enumerate(diff28) if v != 0]
    check("trunc_omit28_count_span", len(nz28) == 63 and min(nz28) == 56 and max(nz28) == 119)
    check("trunc_omit28_split", tuple(sum(1 for k in nz28 if k % 3 == r) for r in (0, 1, 2)) == (21, 20, 22))

    # 6. Locked B_19 engine confirmation
    levels = lift_block_polys(12, 19, MOD_CHK2)
    B, P0, F = levels[19]
    s1 = (B * F[1]) % MOD_CHK2
    b2e2 = (B * B * F[2]) % MOD_CHK2
    defect = (s1 - b2e2) % MOD_CHK2
    check("B19_P0_mod3p91", P0 % MOD_Y == 11068553637747520497753603191258925749006069)
    check("B19_S1_mod3p91", s1 % MOD_Y == 17797215586417220945631820107909829230629883)
    check("B19_defect_mod3p91_0", defect % MOD_Y == 0)
    check("B19_defect_mod3p94_0", defect % MOD_CHK == 0)
    check("B19_defect_mod3p95", defect == 2 * (3 ** 94) and v3(defect) == 94)

    print(f"PASSED={passed} FAILED={failed}")
    print(f"MOD_Y={MOD_Y}")
    print(f"MOD_D={MOD_D}")
    print(f"Q3_30_NONZERO={len(s30)} SPAN=[60,117] SPLIT=(8,0,0)")
    print(f"Q81_29_NONZERO={len(s29)} SPAN=[58,118] GAPS=0 SPLIT=(20,21,20) V3=(15,13,25,8)")
    print(f"Q2187_28_NONZERO={len(s28)} SPAN=[56,117] GAPS=0 SPLIT=(21,20,21) V3=(9,9,34,5,4,0,1)")
    print(f"TRUNC_OMIT30={len(nz30)}/120 SPAN=[60,119] SPLIT=(14,14,14)")
    print(f"B19_DEFECT_V3={v3(defect)} UNIT={defect // (3 ** v3(defect))}")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
