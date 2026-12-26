#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Pentatriacontic Debut Modulo 3^107 Under the B_22 Engine:
  Symmetric 26/50 Twin-Block Emergence of Q_3(sigma)^35, 36/120 Truncation
  Debut at m <= 34, and Full 52/120 Closure at m <= 33

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1); invalid CLI arguments exit 2.
"""
import math
import sys

MOD_Y = 3 ** 107
MOD_D = 3 ** 104
MOD_PREV = 3 ** 106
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
            "usage: verify_mod1127130637840908780976740490797413723399509150616187_pentatriacontic.py [--mutate {1,2,3}]",
            file=sys.stderr,
        )
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 1127130637840908780976740490797413723399509150616187, "MOD_Y_exact", counts)
    check(MOD_D == 41745579179292917813953351511015323088870709282081, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 90..108
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        90: 825237377847536414510522616883092265042802142948285,
        91: 1005972364214871030411237949718359995621442971348807,
        92: 330452640541961936434846928004740821256970435842232,
        93: 260670503287735038802000268895121750188959461263819,
        94: 863258761156217009695485386763807307005859186066413,
        95: 269373478696127316107216339303614735658626371595332,
        96: 24360601658962477976480627722172534725335008221002,
        97: 1113202719410262203154039090636216871968090467089518,
        98: 586461442480382079065341916700701777129613018739212,
        99: 169101090969069940061185524021986624254369279163217,
        100: 445114385405547119571823595740908239190386863168197,
        101: 1041577969399394900024687943256320592130959301964021,
        102: 126782870100074787434969437922342833084718450412246,
        103: 157705521343995467297157105708280109446844901732306,
        104: 0,
        105: 793166004406565438465113678709291138688543476359539,
        106: 626183687689393767209300272665229846333060639231215,
        107: 751420425227272520651160327198275815599672767077458,
        108: 0,
    }
    exp_q = {
        90: 36154963253489725842356724216305666452635394325268,
        91: 39501907445477403914592193342884698500388002258611,
        92: 6119493343369665489534202370458163356610563626708,
        93: 25700021132011922588495199253565471733119789108889,
        94: 36859062944391218345781960695578167229729043271900,
        95: 4988397753631987335318821098215087697381969844358,
        96: 451122252943749592157048661521713606024722374463,
        97: 20614865174264114873222946122892905036446119760917,
        98: 10860397082970038501210035494457440317215055902578,
        99: 24004291274258865204406037311470376808405156107026,
        100: 29115648578638072232380816417376332640553629884896,
        101: 40161270504450068166693119149143228065379045418152,
        102: 2347830927779162730277211813376719131198489822449,
        103: 2920472617481397542539946402005187211978609291339,
        104: 0,
        105: 35561048930508781841515817953827867816445419018069,
        106: 32468783806116713855297051175234140180232773886063,
        107: 13915193059764305937984450503671774362956903094027,
        108: 0,
    }
    if mutate == 1:
        T[107] = (T[107] + 1) % MOD_Y
    for k, val in exp_T.items():
        check(T[k] == val, f"T_{k}", counts)
    for k, val in exp_q.items():
        check(q[k] == val, f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..36 mod 3^104
    c = {}
    for m in range(1, 37):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 37614363189147073369628050711759096258172464610859, "c_28", counts)
    check(c[29] == 34487914010812072714027912104848693229510210174783, "c_29", counts)
    check(c[30] == 21655358037006843988966888843819397838679646234907, "c_30", counts)
    check(c[31] == 858342849140017990811863593721659273529036260456, "c_31", counts)
    check(c[32] == 28876930047087305209820260804915164671076156213297, "c_32", counts)
    check(c[33] == 6776259994809778611775692632103538955898080381865, "c_33", counts)
    check(c[34] == 34530293889044759179442895694296625271041203974067, "c_34", counts)
    check(c[35] == 13915193059764305937984450503671774362956903094027, "c_35_debut", counts)
    check(c[36] == 0, "c_36_zero", counts)
    check(v3(c[35]) == 103 and (c[35] // (3 ** 103)) % 3 == 1, "c_35_unit_mod3", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p35 = poly_pow_dict(Q_dict, 35, 3)
    exp_p35 = [
        (70, 1), (71, 1), (72, 2), (74, 2), (75, 2), (76, 1), (78, 1),
        (80, 1), (81, 1), (82, 2), (84, 2), (85, 2), (86, 1),
        (97, 2), (98, 2), (99, 1), (101, 1), (102, 1), (103, 2), (105, 2),
        (107, 2), (108, 2), (109, 1), (111, 1), (112, 1), (113, 2),
    ]
    if mutate == 2:
        exp_p35 = exp_p35[:-1]
    check(sorted(p35.items()) == exp_p35, "Q3_35_exact_26", counts)
    check(len(p35) == 26 and min(p35) == 70 and max(p35) == 113, "Q3_35_span", counts)
    check(tuple(sum(1 for k in p35 if k % 3 == r) for r in (0, 1, 2)) == (10, 8, 8), "Q3_35_split", counts)
    check(all(p35.get(k + 27, 0) == (2 * p35[k]) % 3 for k in p35 if k + 27 < N_SERIES), "Q3_35_shift27_sym", counts)

    total_closed = 0
    for m, mn, mp, lo, exp_len, exp_sp in [
        (34, 81, 27, 68, 52, (17, 17, 18)),
        (33, 2187, 729, 66, 54, (18, 18, 18)),
        (32, 177147, 59049, 64, 56, (18, 19, 19)),
        (31, 4782969, 1594323, 62, 58, (19, 19, 20)),
        (30, 129140163, 43046721, 60, 60, (20, 20, 20)),
        (29, 3486784401, 1162261467, 58, 62, (20, 21, 21)),
        (28, 94143178827, 31381059609, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, val) for k, val in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)
        total_closed += len(pn)
    check(total_closed == 406, "septuple_frozen_406", counts)

    # 5. Truncation checks 0..119 mod 3^104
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

    exp_trunc = {
        35: (0, None, (0, 0, 0), {}),
        34: (36, (70, 119), (12, 14, 10), {103: 36}),
        33: (52, (68, 119), (17, 17, 18), {100: 22, 101: 21, 102: 8, 103: 1}),
        32: (54, (66, 119), (18, 18, 18), {97: 36, 98: 13, 99: 4, 100: 1}),
        31: (56, (64, 119), (18, 19, 19), {93: 32, 94: 18, 95: 3, 96: 2, 97: 1}),
        30: (58, (62, 119), (19, 19, 20), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1, 95: 1, 96: 1}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    for m_max, (ecnt, espan, esplit, ev3) in exp_trunc.items():
        err = [0] * N_SERIES
        for m in range(m_max + 1, 36):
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

    # 6. B_22 = 3^22 engine verification mod 3^107
    B22, P0_22, F22 = lift_block_polys(12, 22, MOD_B22, 10)
    s1_22 = (B22 * F22[1]) % MOD_B22
    d22 = (s1_22 - B22 * B22 * F22[2]) % MOD_B22
    if mutate == 3:
        d22 = (d22 + 1) % MOD_B22
    check(B22 == 31381059609, "B22_exact", counts)
    check(P0_22 % MOD_Y == 593755562780307170153777800473088827522401777841299, "B22_P0_mod3p107", counts)
    check(s1_22 % MOD_Y == 191039985265231642643363489128463860068526271127459, "B22_S1_mod3p107", counts)
    check(d22 % MOD_Y == 0 and v3(d22) == 109 and (d22 // (3 ** 109)) % 3 == 2, "B22_defect_v3_109", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
