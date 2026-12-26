#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Second Tetratriacontic Level Modulo 3^105 Under the Promoted B_22 Engine:
  (5,5,6) Surge of Q_9(sigma)^34 to 46/52, Pair Closure of Q_243(sigma)^33 to 52/54,
  and 43/120 Truncation Jump at m <= 33

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1); invalid CLI arguments exit 2.
"""
import math
import sys

MOD_Y = 3 ** 105
MOD_D = 3 ** 102
MOD_PREV = 3 ** 104
MOD_B22 = 3 ** 112
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)


def check(cond, label, counts):
    if cond:
        counts[0] += 1
    else:
        counts[1] += 1
        print("FAIL:", label)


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


def lift_block_polys(r_start, r_target, mod, d):
    Bk = 3 ** r_start
    P0 = 1
    F = [0] * (d + 1)
    F[0] = 1
    for j in range(1, Bk):
        if j % 3 == 0:
            continue
        inv_j = pow(j, -1, mod)
        P0 = (P0 * j) % mod
        for k in range(d, 0, -1):
            F[k] = (F[k] + F[k - 1] * inv_j) % mod
    for r in range(r_start, r_target):
        B = 3 ** r
        def shift_poly(poly, s):
            out = [0] * (d + 1)
            for i in range(d + 1):
                pi = poly[i]
                if pi == 0:
                    continue
                sp = 1
                for k in range(i + 1):
                    out[i - k] = (out[i - k] + pi * math.comb(i, k) * sp) % mod
                    sp = (sp * s) % mod
            return out
        def mul_poly(a, b):
            out = [0] * (d + 1)
            for i in range(d + 1):
                ai = a[i]
                if ai == 0:
                    continue
                for j in range(d + 1 - i):
                    out[i + j] = (out[i + j] + ai * b[j]) % mod
            return out
        F1 = shift_poly(F, B)
        F2 = shift_poly(F, 2 * B)
        c1, c2 = F1[0], F2[0]
        inv_c1, inv_c2 = pow(c1, -1, mod), pow(c2, -1, mod)
        F1n = [(x * inv_c1) % mod for x in F1]
        F2n = [(x * inv_c2) % mod for x in F2]
        P0 = (P0 * P0 % mod) * (P0 * c1 % mod * c2 % mod) % mod
        F = mul_poly(mul_poly(F, F1n), F2n)
    return 3 ** r_target, P0, F


def main():
    mutate = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
        mutate = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print(
            "usage: verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py [--mutate {1,2,3}]",
            file=sys.stderr,
        )
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 125236737537878753441860054533045969266612127846243, "MOD_Y_exact", counts)
    check(MOD_D == 4638397686588101979328150167890591454318967698009, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 90..106
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        90: 73816952620263893859362289684816449443129375870827,
        91: 4078463911841002876357513453992241488545948578863,
        92: 79979165466204429551126818938648882723746180149746,
        93: 10197028211977531918280159829029811655735205571333,
        94: 111838335928944489044325059565531491406186418988955,
        95: 18900003620369809223496230237522797125402115902846,
        96: 24360601658962477976480627722172534725335008221002,
        97: 111308819107232175619158654371849117835193444319574,
        98: 85514492328867065297901698568517900063164507354240,
        99: 43864353431191186619325469488940654987757151316974,
        100: 69404172791910859246243432141770331390550479629468,
        101: 39684069096364872489807506991952837998062279194077,
        102: 1546132562196033993109383389296863818106322566003,
        103: 32468783806116713855297051175234140180232773886063,
        104: 0,
        105: 41745579179292917813953351511015323088870709282081,
        106: 0,
    }
    exp_q = {
        90: 3686179447373011987059673041071526272402620439205,
        91: 2394725952772588079966991999759966865836260674539,
        92: 1481095656781563510206052202567571902291595928699,
        93: 2508032699071412691854448414112514461524950618844,
        94: 4390279138274504490484909520344027049496269385837,
        95: 350000067043885355990670930324496243063002146349,
        96: 451122252943749592157048661521713606024722374463,
        97: 2061274427911706955910345451330539219170248968881,
        98: 1583601709793834542553735158676257408577120506560,
        99: 812302841318355307765286472017419536810317616981,
        100: 1285262459109460356411915410032783914639823696842,
        101: 3054089011745252332067917806018496430827303834080,
        102: 2347830927779162730277211813376719131198489822449,
        103: 2920472617481397542539946402005187211978609291339,
        104: 0,
        105: 3092265124392067986218766778593727636212645132006,
        106: 0,
    }
    if mutate == 1:
        T[105] = (T[105] + 1) % MOD_Y
    for k, val in exp_T.items():
        check(T[k] == val, f"T_{k}", counts)
    for k, val in exp_q.items():
        check(q[k] == val, f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..35 mod 3^102
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 507181696442257535002849368634364623620723026787, "c_28", counts)
    check(c[29] == 2019130204695358858730860929614553049277436288720, "c_29", counts)
    check(c[30] == 3101767290654436071654288172257032021403775442871, "c_30", counts)
    check(c[31] == 858342849140017990811863593721659273529036260456, "c_31", counts)
    check(c[32] == 1046543927558693333851359797571615945162350025243, "c_32", counts)
    check(c[33] == 2137862308221676632447542464212947501579112683856, "c_33", counts)
    check(c[34] == 2061510082928045324145844519062485090808430088004, "c_34_lift", counts)
    check(c[35] == 0, "c_35_zero", counts)
    check(v3(c[34]) == 100 and (c[34] // (3 ** 100)) % 9 == 4, "c_34_unit_mod9", counts)
    for m_u, exp_v3, exp_u243 in [
        (28, 81, 128), (29, 84, 17), (30, 87, 235),
        (31, 90, 172), (32, 93, 67), (33, 97, 112),
    ]:
        check(v3(c[m_u]) == exp_v3 and (c[m_u] // (3 ** exp_v3)) % 243 == exp_u243, f"c_{m_u}_u243", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p34 = poly_pow_dict(Q_dict, 34, 9)
    p34_prev = poly_pow_dict(Q_dict, 34, 3)
    new34 = sorted((k, v) for k, v in p34.items() if k not in p34_prev)
    exp_new34 = [
        (84, 6), (85, 6), (86, 3), (87, 6), (88, 6), (89, 6), (90, 3), (91, 3),
        (110, 3), (113, 6), (114, 3), (115, 3), (116, 6), (117, 3), (118, 3), (119, 3),
    ]
    if mutate == 2:
        exp_new34 = exp_new34[:-1]
    check(new34 == exp_new34, "Q9_34_new_16", counts)
    check(tuple(sum(1 for k, _ in new34 if k % 3 == r) for r in (0, 1, 2)) == (5, 5, 6), "Q9_34_new_split_556", counts)
    check(len(p34) == 46 and min(p34) == 68 and max(p34) == 119, "Q9_34_span", counts)
    check(tuple(sum(1 for k in p34 if k % 3 == r) for r in (0, 1, 2)) == (15, 15, 16), "Q9_34_split", counts)
    check(tuple(sum(1 for v in p34.values() if v3(v) == e) for e in range(2)) == (30, 16), "Q9_34_v3", counts)
    check([k for k in range(68, 120) if k not in p34] == [83, 92, 93, 94, 111, 112], "Q9_34_gaps_6", counts)

    p33 = poly_pow_dict(Q_dict, 33, 243)
    p33_prev = poly_pow_dict(Q_dict, 33, 81)
    new33 = sorted((k, v) for k, v in p33.items() if k not in p33_prev)
    check(new33 == [(103, 162), (107, 162)], "Q243_33_new_2", counts)
    check(len(p33) == 52 and min(p33) == 66 and max(p33) == 119, "Q243_33_span", counts)
    check(tuple(sum(1 for k in p33 if k % 3 == r) for r in (0, 1, 2)) == (18, 18, 16), "Q243_33_split", counts)
    check(tuple(sum(1 for v in p33.values() if v3(v) == e) for e in range(5)) == (10, 18, 15, 7, 2), "Q243_33_v3", counts)
    check([k for k in range(66, 120) if k not in p33] == [92, 110], "Q243_33_gaps_2", counts)

    p34_27 = poly_pow_dict(Q_dict, 34, 27)
    check(len(p34_27) == 52 and min(p34_27) == 68 and max(p34_27) == 119, "Q27_34_full_52", counts)

    for m, mn, mp, lo, exp_len, exp_sp, exp_vc in [
        (32, 19683, 6561, 64, 56, (18, 19, 19), (20, 19, 14, 0, 3)),
        (31, 531441, 177147, 62, 58, (19, 19, 20), (22, 18, 11, 4, 1, 1, 1)),
        (30, 14348907, 4782969, 60, 60, (20, 20, 20), (8, 12, 13, 21, 5, 1)),
        (29, 387420489, 129140163, 58, 62, (20, 21, 21), (15, 13, 25, 8, 0, 1)),
        (28, 10460353203, 3486784401, 56, 64, (21, 21, 22), (9, 9, 34, 5, 4, 0, 1, 1, 0, 0, 1)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, v) for k, v in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)
        vc = tuple(sum(1 for v in pn.values() if v3(v) == e) for e in range(len(exp_vc)))
        check(vc == exp_vc and sum(vc) == exp_len, f"Q{mn}_{m}_v3_counts", counts)

    # 5. Truncation checks 0..119 mod 3^102
    terms = {}
    q_pow = {0: 1}
    for m in range(1, 35):
        q_pow = poly_mul_dict(q_pow, Q_dict, MOD_D)
        cm = c[m]
        if cm == 0:
            terms[m] = [0] * N_SERIES
            continue
        gm = pow_gamma_series(1 - 2 * m, N_SERIES - 1, MOD_D)
        tl = [0] * N_SERIES
        for idx, qv in q_pow.items():
            coef = (cm * qv) % MOD_D
            for j in range(N_SERIES - idx):
                tl[idx + j] = (tl[idx + j] + coef * gm[j]) % MOD_D
        terms[m] = tl

    exp_trunc = {
        34: (0, None, (0, 0, 0), {}),
        33: (43, (68, 116), (14, 14, 15), {100: 22, 101: 21}),
        32: (54, (66, 119), (18, 18, 18), {97: 36, 98: 13, 99: 4, 100: 1}),
        31: (56, (64, 119), (18, 19, 19), {93: 32, 94: 18, 95: 3, 96: 2, 97: 1}),
        30: (58, (62, 119), (19, 19, 20), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1, 95: 1, 96: 1}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    # Direct Hensel extraction of d = (y - gamma)/27 mod 3^102 (non-tautological check for m <= 34)
    rhs = [0] * N_SERIES
    rhs[0] = 1
    rhs[1] = INV2
    for k in range(2, N_SERIES):
        rhs[k] = (54 * q[k]) % MOD_Y
    y_dir = [0] * N_SERIES
    y_dir[0] = 1
    for k in range(1, N_SERIES):
        conv = sum(y_dir[i] * y_dir[k - i] for i in range(1, k)) % MOD_Y
        y_dir[k] = ((rhs[k] - conv) * INV2) % MOD_Y
    gamma_dir = pow_gamma_series(1, N_SERIES - 1, MOD_Y)
    d_direct = [0] * N_SERIES
    div27_ok = True
    for k in range(N_SERIES):
        diff = (y_dir[k] - gamma_dir[k]) % MOD_Y
        if diff % 27 != 0:
            div27_ok = False
        d_direct[k] = (diff // 27) % MOD_D
    s34 = [0] * N_SERIES
    for m in range(1, 35):
        tm = terms[m]
        for k in range(N_SERIES):
            s34[k] = (s34[k] + tm[k]) % MOD_D
    check(div27_ok and all(s34[k] == d_direct[k] for k in range(N_SERIES)), "trunc_m34_vs_direct", counts)

    for m_max, (ecnt, espan, esplit, ev3) in exp_trunc.items():
        err = [0] * N_SERIES
        for m in range(m_max + 1, 35):
            tm = terms[m]
            for k in range(N_SERIES):
                err[k] = (err[k] + tm[k]) % MOD_D
        nz = [k for k in range(N_SERIES) if err[k] != 0]
        sp = tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2))
        span = (min(nz), max(nz)) if nz else None
        vh = {}
        for k in nz:
            e = v3(err[k])
            vh[e] = vh.get(e, 0) + 1
        check(len(nz) == ecnt and span == espan, f"trunc_m{m_max}_span", counts)
        check(sp == esplit and dict(sorted(vh.items())) == ev3, f"trunc_m{m_max}_v3", counts)

    # 6. Promoted B_22 = 3^22 engine verification
    B22, P0_22, F22 = lift_block_polys(12, 22, MOD_B22, 10)
    s1_22 = (B22 * F22[1]) % MOD_B22
    d22 = (s1_22 - B22 * B22 * F22[2]) % MOD_B22
    if mutate == 3:
        d22 = (d22 + 1) % MOD_B22
    check(B22 == 31381059609, "B22_exact", counts)
    check(P0_22 % MOD_Y == 92808612628792156386337582340904950455953266456327, "B22_P0_mod3p105", counts)
    check(s1_22 % MOD_Y == 65803247727352889201503434595417890801914143281216, "B22_S1_mod3p105", counts)
    check(d22 % MOD_Y == 0 and v3(d22) == 109 and (d22 // (3 ** 109)) % 3 == 2, "B22_defect_v3_109", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
