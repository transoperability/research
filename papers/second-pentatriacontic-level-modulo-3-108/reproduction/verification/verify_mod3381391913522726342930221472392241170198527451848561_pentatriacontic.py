#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Second Pentatriacontic Level Modulo 3^108 Under the B_22 Engine:
  The 14-Entry Lift of Q_9(sigma)^35 to 40/50, Penultimate Defect-Free
  Ceiling of B_22, and Frozen Septuple Closure (406/406)

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1).
"""
import math
import sys

MOD_Y = 3 ** 108
MOD_D = 3 ** 105
MOD_PREV = 3 ** 107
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
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        mutate = 1
    elif len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
        mutate = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: verify_...pentatriacontic.py [--mutate {1,2,3} | --negative]", file=sys.stderr)
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 3381391913522726342930221472392241170198527451848561, "MOD_Y_exact", counts)
    check(MOD_D == 125236737537878753441860054533045969266612127846243, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 90..109
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        90: 1952368015688445195487263107680505988442311293564472,
        91: 1005972364214871030411237949718359995621442971348807,
        92: 2584713916223779498388327909599568268055988737074606,
        93: 2514931778969552600755481250489949196987977762496193,
        94: 3117520036838034571648966368358634753804877487298787,
        95: 1396504116537036097083956830101028459058135522211519,
        96: 2278621877340780039929961609316999981524353309453376,
        97: 1113202719410262203154039090636216871968090467089518,
        98: 586461442480382079065341916700701777129613018739212,
        99: 169101090969069940061185524021986624254369279163217,
        100: 445114385405547119571823595740908239190386863168197,
        101: 2168708607240303681001428434053734315530468452580208,
        102: 126782870100074787434969437922342833084718450412246,
        103: 157705521343995467297157105708280109446844901732306,
        104: 0,
        105: 1920296642247474219441854169506704862088052626975726,
        106: 626183687689393767209300272665229846333060639231215,
        107: 3005681700909090082604641308793103262398691068309832,
        108: 1127130637840908780976740490797413723399509150616187,
        109: 0,
    }
    exp_q = {
        90: 36154963253489725842356724216305666452635394325268,
        91: 81247486624770321728545544853900021589258711540692,
        92: 47865072522662583303487553881473486445481272908789,
        93: 109191179490597758216401902275596117910861207673051,
        94: 120350221302977053973688663717608813407470461836062,
        95: 88479556112217822963225524120245733875123388408520,
        96: 42196701432236667406110400172537036694895431656544,
        97: 20614865174264114873222946122892905036446119760917,
        98: 10860397082970038501210035494457440317215055902578,
        99: 65749870453551783018359388822485699897275865389107,
        100: 70861227757930990046334167928391655729424339166977,
        101: 40161270504450068166693119149143228065379045418152,
        102: 2347830927779162730277211813376719131198489822449,
        103: 2920472617481397542539946402005187211978609291339,
        104: 0,
        105: 35561048930508781841515817953827867816445419018069,
        106: 74214362985409631669250402686249463269103483168144,
        107: 55660772239057223751937802014687097451827612376108,
        108: 83491158358585835627906703022030646177741418564162,
        109: 0,
    }
    if mutate == 1:
        exp_T[108] = (exp_T[108] + 1) % MOD_Y
    check(all(T[k] % 27 == 0 for k in range(2, N_SERIES)), "T_div_27_all", counts)
    check(all((54 * q[k]) % MOD_Y == T[k] for k in range(2, N_SERIES)), "54q_eq_T_all", counts)
    for k in range(90, 110):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Catalan coefficients c_28..c_36 mod 3^105 (true binomial expansion of D = (y - gamma)/27)
    c = {}
    for m in range(1, 37):
        val = ((-1) ** (m - 1)) * catalan(m - 1) * pow(3, 3 * m - 3)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 121105521547732908997534753733789742435913883175021, "c_28", counts)
    check(c[29] == 34487914010812072714027912104848693229510210174783, "c_29", counts)
    check(c[30] == 21655358037006843988966888843819397838679646234907, "c_30", counts)
    check(c[31] == 42603922028432935804765215104736982362399745542537, "c_31", counts)
    check(c[32] == 112368088405673140837726963826945810848817574777459, "c_32", counts)
    check(c[33] == 48521839174102696425729044143118862044768789663946, "c_33", counts)
    check(c[34] == 118021452247630594807349598716327271448782622538229, "c_34", counts)
    check(c[35] == 97406351418350141565891153525702420540698321658189, "c_35_exact", counts)
    check(c[36] == 0, "c_36_zero", counts)
    check(v3(c[35]) == 103 and (c[35] // (3 ** 103)) % 9 == 7, "c_35_unit_mod9", counts)
    check(v3(catalan(34)) == 1 and ((catalan(34) // 3) * pow(2, -34, 27)) % 27 == 16, "c_35_unreduced_unit_mod27", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p35_3 = poly_pow_dict(Q_dict, 35, 3)
    p35_9 = poly_pow_dict(Q_dict, 35, 9)
    new_35 = sorted((k, val) for k, val in p35_9.items() if k not in p35_3)
    exp_new_35 = [
        (87, 3), (89, 6), (90, 6), (91, 3), (93, 3), (94, 3), (95, 6),
        (106, 6), (110, 3), (114, 3), (115, 6), (116, 6), (117, 3), (119, 3),
    ]
    if mutate == 2:
        exp_new_35 = exp_new_35[:-1]
    check(new_35 == exp_new_35, "Q9_35_new14", counts)
    check(len(p35_9) == 40 and min(p35_9) == 70 and max(p35_9) == 119, "Q9_35_span", counts)
    check(tuple(sum(1 for k in p35_9 if k % 3 == r) for r in (0, 1, 2)) == (15, 12, 13), "Q9_35_split", counts)
    gaps_35 = [k for k in range(70, 120) if k not in p35_9]
    check(gaps_35 == [73, 77, 79, 83, 88, 92, 96, 100, 104, 118], "Q9_35_gaps10", counts)
    vh35 = {e: sum(1 for val in p35_9.values() if v3(val) == e) for e in sorted(set(v3(val) for val in p35_9.values()))}
    check(vh35 == {0: 26, 1: 14}, "Q9_35_v3_hist", counts)

    total_closed = 0
    for m, mn, mp, lo, exp_len, exp_sp in [
        (34, 243, 81, 68, 52, (17, 17, 18)),
        (33, 6561, 2187, 66, 54, (18, 18, 18)),
        (32, 531441, 177147, 64, 56, (18, 19, 19)),
        (31, 14348907, 4782969, 62, 58, (19, 19, 20)),
        (30, 387420489, 129140163, 60, 60, (20, 20, 20)),
        (29, 10460353203, 3486784401, 58, 62, (20, 21, 21)),
        (28, 282429536481, 94143178827, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, val) for k, val in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)
        total_closed += len(pn)
    check(total_closed == 406, "septuple_frozen_406", counts)

    # 5. Truncation checks 0..119 mod 3^105
    terms = {}
    q_pow = {0: 1}
    for m in range(1, 36):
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

    # Direct square root y = (1 + sigma/2 + 54 Q)^(1/2) mod 3^108 and d_direct = (y - gamma)/27 mod 3^105
    A = [0] * N_SERIES
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES):
        A[k] = T[k]
    y_dir = [0] * N_SERIES
    y_dir[0] = 1
    for k in range(1, N_SERIES):
        conv = sum(y_dir[i] * y_dir[k - i] for i in range(1, k)) % MOD_Y
        y_dir[k] = ((A[k] - conv) * INV2) % MOD_Y
    gamma_Y = pow_gamma_series(1, N_SERIES - 1, MOD_Y)
    check(all((y_dir[k] - gamma_Y[k]) % 27 == 0 for k in range(N_SERIES)), "y_minus_gamma_div_27_all", counts)
    d_direct = [(((y_dir[k] - gamma_Y[k]) % MOD_Y) // 27) % MOD_D for k in range(N_SERIES)]

    exp_trunc = {
        35: (0, None, (0, 0, 0), {}),
        34: (48, (70, 119), (14, 17, 17), {103: 36, 104: 12}),
        33: (52, (68, 119), (17, 17, 18), {100: 22, 101: 21, 102: 8, 103: 1}),
        32: (54, (66, 119), (18, 18, 18), {97: 36, 98: 13, 99: 4, 100: 1}),
        31: (56, (64, 119), (18, 19, 19), {93: 32, 94: 18, 95: 3, 96: 2, 97: 1}),
        30: (58, (62, 119), (19, 19, 20), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1, 95: 1, 96: 1}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    for m_max, (ecnt, espan, esplit, ev3) in exp_trunc.items():
        psum = [0] * N_SERIES
        for m in range(1, m_max + 1):
            tm = terms[m]
            for k in range(N_SERIES):
                psum[k] = (psum[k] + tm[k]) % MOD_D
        err = [(d_direct[k] - psum[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k in range(N_SERIES) if err[k] != 0]
        sp = tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2))
        span = (min(nz), max(nz)) if nz else None
        vh = {}
        for k in nz:
            e = v3(err[k])
            vh[e] = vh.get(e, 0) + 1
        check(len(nz) == ecnt and span == espan, f"trunc_m{m_max}_span", counts)
        check(sp == esplit and dict(sorted(vh.items())) == ev3, f"trunc_m{m_max}_v3", counts)

    # 6. B_22 = 3^22 engine verification mod 3^108
    B22, P0_22, F22 = lift_block_polys(12, 22, MOD_B22, 10)
    s1_22 = (B22 * F22[1]) % MOD_B22
    d22 = (s1_22 - B22 * B22 * F22[2]) % MOD_B22
    if mutate == 3:
        d22 = (d22 + 1) % MOD_B22
    check(B22 == 31381059609, "B22_exact", counts)
    check(P0_22 % MOD_Y == 593755562780307170153777800473088827522401777841299, "B22_P0_mod3p108", counts)
    check(s1_22 % MOD_Y == 2445301260947049204596844470723291306867544572359833, "B22_S1_mod3p108", counts)
    check(d22 % MOD_Y == 0 and v3(d22) == 109 and (d22 // (3 ** 109)) % 3 == 2, "B22_defect_v3_109", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
