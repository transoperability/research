#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Second Tritriacontic Level Modulo 3^102:
  Balanced (6,6,6) Surge of Q_9(sigma)^33 to 28/54 (Split (16,6,6)),
  49/120 Truncation Jump at m <= 32, and Frozen Quintuple Closure
  Under the B_21 Engine

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1).
"""
import math
import sys

MOD_Y = 3 ** 102
MOD_D = 3 ** 99
MOD_PREV = 3 ** 101
MOD_B21 = 3 ** 106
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


def poly_mul_dict_full(a, b, mod):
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


def poly_pow_dict_full(a, e, mod):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict_full(res, base, mod)
        base = poly_mul_dict_full(base, base, mod)
        e >>= 1
    return res


def lift_block_polys(r_start, r_target, mod):
    d = (105 // r_start) + 1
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
    args = sys.argv[1:]
    mutate = 0
    if not args:
        pass
    elif len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
        mutate = int(args[1])
    else:
        print(f"USAGE: python3 {sys.argv[0]} [--mutate {{1,2,3}}]")
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 4638397686588101979328150167890591454318967698009, "MOD_Y_exact", counts)
    check(MOD_D == 171792506910670443678820376588540424234035840667, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 90..103
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        90: 4240987321442364169440037166457577628344860400692,
        91: 4078463911841002876357513453992241488545948578863,
        92: 1126404794206695902548266084508828000323729283593,
        93: 920232838801327959623859493248628747097270175315,
        94: 516791450830041540449455536157296502531194236739,
        95: 346412874017401306183629565960431308126245110810,
        96: 1168613226021968079839876882719577453740169730957,
        97: 4625672315705830094611200510365514385857187265367,
        98: 2023333970281229669994995546487253885423088790078,
        99: 2118774251898268805372117977925331898886442034893,
        100: 4466605179677431535649329791302051030084931857342,
        101: 2576887603660056655182305648828106363510537610005,
        102: 1546132562196033993109383389296863818106322566003,
        103: 0,
    }
    exp_q = {
        90: 78536802248932669804445132712177363487867785198,
        91: 161423362933872312142327104108941350793794745868,
        92: 106755601496199960775489189859248508419309203363,
        93: 102937602322026480350963141872948522248448849506,
        94: 95466465507743398514400105630516443645373369162,
        95: 6415053222544468633030177147415394594930465015,
        96: 107537239122408704799407908344632757556650693129,
        97: 171556851894332075443321308856594552595854721544,
        98: 37469147597800549444351769379393590470797940557,
        99: 125132813675673533050004965663257839874174254313,
        100: 82714910734767250660172773913000945001572812173,
        101: 133616394263854789527971404013309218848694542741,
        102: 114528337940446962452546917725693616156023893778,
        103: 0,
    }
    if mutate == 1:
        T[102] = (T[102] + 1) % MOD_Y
    for k, val in exp_T.items():
        check(T[k] == val, f"T_{k}", counts)
    for k, val in exp_q.items():
        check(q[k] == val, f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..35 mod 3^99
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 163596682620916647645208615457283775152651345453, "c_28", counts)
    check(c[29] == 129412628677983978263836787140608382703042041383, "c_29", counts)
    check(c[30] == 9502166262368085435521393663304385191130310865, "c_30", counts)
    check(c[31] == 171172821497336216096582087367497576592892897788, "c_31", counts)
    check(c[32] == 15788886094670671778437538040373399758134981241, "c_32", counts)
    check(c[33] == 76352225293631308301697945150462410770682595852, "c_33_lift", counts)
    check(c[34] == 0 and c[35] == 0, "c_34_35_zero", counts)
    check(v3(c[33]) == 97 and (c[33] // (3 ** 97)) % 9 == 4, "c_33_unit_mod9", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}
    Q_dict_33 = dict(Q_dict)
    if mutate == 2:
        Q_dict_33[2] = (Q_dict_33[2] + 1) % MOD_D

    p33 = poly_pow_dict(Q_dict_33, 33, 9)
    p33_prev = poly_pow_dict(Q_dict_33, 33, 3)
    new33 = sorted((k, v) for k, v in p33.items() if k not in p33_prev)
    exp_new33 = [
        (67, 3), (70, 6), (71, 3), (73, 6), (74, 6), (77, 6),
        (81, 3), (84, 3), (87, 6), (94, 6), (97, 3), (98, 6),
        (100, 3), (101, 3), (104, 3), (111, 6), (114, 6), (117, 3),
    ]
    check(new33 == exp_new33, "Q9_33_new_18", counts)
    p33_full = poly_pow_dict_full({2: Q_dict_33[2] % 9, 3: Q_dict_33[3] % 9, 4: Q_dict_33[4] % 9, 5: Q_dict_33[5] % 9}, 33, 9)
    check(
        len(p33_full) == 39
        and min(p33_full) == 66
        and max(p33_full) == 132
        and tuple(sum(1 for k in p33_full if k % 3 == r) for r in (0, 1, 2)) == (21, 9, 9)
        and tuple(sum(1 for v in p33_full.values() if v3(v) == e) for e in range(2)) == (15, 24)
        and sum(1 for k in p33_full if k >= N_SERIES) == 11,
        "Q9_33_untruncated_39",
        counts,
    )
    check(tuple(sum(1 for k, _ in new33 if k % 3 == r) for r in (0, 1, 2)) == (6, 6, 6), "Q9_33_new_balanced_666", counts)
    check(len(p33) == 28 and min(p33) == 66 and max(p33) == 117, "Q9_33_span", counts)
    check(tuple(sum(1 for k in p33 if k % 3 == r) for r in (0, 1, 2)) == (16, 6, 6), "Q9_33_split", counts)
    check(tuple(sum(1 for v in p33.values() if v3(v) == e) for e in range(2)) == (10, 18), "Q9_33_v3", counts)
    check([k for k in range(66, 120) if k not in p33] == [68, 76, 79, 80, 82, 83, 85, 86, 88, 89, 90, 91, 92, 95, 103, 106, 107, 108, 109, 110, 112, 113, 115, 116, 118, 119], "Q9_33_gaps_26", counts)

    for m, mn, mp, lo, exp_len, exp_sp in [
        (32, 729, 243, 64, 56, (18, 19, 19)),
        (31, 19683, 6561, 62, 58, (19, 19, 20)),
        (30, 531441, 177147, 60, 60, (20, 20, 20)),
        (29, 14348907, 4782969, 58, 62, (20, 21, 21)),
        (28, 387420489, 129140163, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, v) for k, v in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)

    # 5. Truncation checks 0..119 mod 3^99
    terms = {}
    q_pow = {0: 1}
    for m in range(1, 34):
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
        33: (0, None, (0, 0, 0), {}),
        32: (49, (66, 119), (17, 16, 16), {97: 36, 98: 13}),
        31: (56, (64, 119), (18, 19, 19), {93: 32, 94: 18, 95: 3, 96: 2, 97: 1}),
        30: (58, (62, 119), (19, 19, 20), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1, 95: 1, 96: 1}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    for m_max, (ecnt, espan, esplit, ev3) in exp_trunc.items():
        err = [0] * N_SERIES
        for m in range(m_max + 1, 34):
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

    # 6. Carried-over B_21 = 3^21 engine verification
    B21, P0_21, F21 = lift_block_polys(12, 21, MOD_B21)
    s1_21 = (B21 * F21[1]) % MOD_B21
    d21 = (s1_21 - B21 * B21 * F21[2]) % MOD_B21
    if mutate == 3:
        d21 = (d21 + 1) % MOD_B21
    check(B21 == 10460353203, "B21_exact", counts)
    check(P0_21 % MOD_Y == 873816953942898078476400676951413352783417728962, "B21_P0_mod3p102", counts)
    check(s1_21 % MOD_Y == 2437157323235292192648275355385847807478301603008, "B21_S1_mod3p102", counts)
    check(d21 % MOD_Y == 0 and v3(d21) == 104 and (d21 // (3 ** 104)) % 3 == 2, "B21_defect_v3_104", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
