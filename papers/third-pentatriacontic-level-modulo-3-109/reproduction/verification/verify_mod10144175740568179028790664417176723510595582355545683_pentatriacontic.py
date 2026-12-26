#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Third Pentatriacontic Level Modulo 3^109: Final Defect-Free Ceiling
  of the B_22 Engine (v_3 = 109), 48/50 Lift of Q_27(sigma)^35 with Twin
  Gap {77, 96}, and Truncation Lift to 48/120 at m <= 34

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} (alias: --negative {1,2,3}) for adversarial negative controls (exits 1); invalid arguments exit 2.
"""
import math
import sys

MOD_Y = 3 ** 109
MOD_D = 3 ** 106
MOD_PREV = 3 ** 108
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


def _usage(prog):
    sys.stderr.write(f"Usage: {prog} [--mutate {{1,2,3}} | --negative {{1,2,3}}]\n")


def main():
    mutate = 0
    args = sys.argv[1:]
    if len(args) == 0:
        mutate = 0
    elif len(args) == 2 and args[0] in ("--mutate", "--negative") and args[1] in ("1", "2", "3"):
        mutate = int(args[1])
    else:
        _usage(sys.argv[0])
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 10144175740568179028790664417176723510595582355545683, "MOD_Y_exact", counts)
    check(MOD_D == 375710212613636260325580163599137907799836383538729, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 100..110
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        100: 445114385405547119571823595740908239190386863168197,
        101: 5550100520763030023931649906445975485728995904428769,
        102: 3508174783622801130365190910314584003283245902260807,
        103: 6920489348389448153157600050492762449843899805429428,
        104: 3381391913522726342930221472392241170198527451848561,
        105: 8683080469292926905302297114291187202485107530672848,
        106: 4007575601212120110139521745057471016531588091079776,
        107: 9768465527954542768465084253577585602795745972006954,
        108: 4508522551363635123906961963189654893598036602464748,
        109: 6762783827045452685860442944784482340397054903697122,
        110: 0,
    }
    exp_q = {
        100: 196097965295809743488194222461437624996036467013220,
        101: 290634745580207575050413228215235166598603301110638,
        102: 252821306003536669613997320879468657664422745514935,
        103: 128157210155360150984400000935051156478590737137582,
        104: 250473475075757506883720109066091938533224255692486,
        105: 160797786468387535283375872486873837083057546864312,
        106: 74214362985409631669250402686249463269103483168144,
        107: 180897509776935977193797856547733066718439740222351,
        108: 83491158358585835627906703022030646177741418564162,
        109: 125236737537878753441860054533045969266612127846243,
        110: 0,
    }
    if mutate == 1:
        exp_T[109] = (exp_T[109] + 1) % MOD_Y
    for k in range(100, 111):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Catalan coefficients c_28..c_36 mod 3^106 (unsigned convention: C_{m-1} * 3^{3m-2} / 2^{m-1})
    c = {}
    for m in range(1, 37):
        val = catalan(m - 1) * pow(3, 3 * m - 2)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 12393647970437533332975902397768680492094734013666, "c_28", counts)
    check(c[29] == 103463742032436218142083736314546079688530630524349, "c_29", counts)
    check(c[30] == 310744138502615728358679497067679714283797444834008, "c_30", counts)
    check(c[31] == 127811766085298807414295645314210947087199236627611, "c_31", counts)
    check(c[32] == 38605947396616837812399272118300475253383659206352, "c_32", counts)
    check(c[33] == 145565517522308089277187132429356586134306368991838, "c_33", counts)
    check(c[34] == 21645855870744475903531367450156093453488515924042, "c_34", counts)
    check(c[35] == 292219054255050424697673460577107261622094964974567, "c_35_exact", counts)
    check(c[36] == 0, "c_36_zero", counts)
    check(v3(c[35]) == 104 and (c[35] // (3 ** 104)) % 27 == 7, "c_35_unit_mod27", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p35_9 = poly_pow_dict(Q_dict, 35, 9)
    p35_27 = poly_pow_dict(Q_dict, 35, 27)
    new_35 = sorted((k, val) for k, val in p35_27.items() if k not in p35_9)
    exp_new_35 = [
        (73, 18), (79, 18), (83, 9), (88, 18), (92, 18), (100, 18), (104, 18), (118, 18),
    ]
    if mutate == 2:
        exp_new_35 = exp_new_35[:-1]
    check(new_35 == exp_new_35, "Q27_35_new8", counts)
    check(len(p35_27) == 48 and min(p35_27) == 70 and max(p35_27) == 119, "Q27_35_span", counts)
    check(tuple(sum(1 for k in p35_27 if k % 3 == r) for r in (0, 1, 2)) == (15, 17, 16), "Q27_35_split", counts)
    gaps_35 = [k for k in range(70, 120) if k not in p35_27]
    check(gaps_35 == [77, 96], "Q27_35_twin_gap", counts)
    vh35 = {e: sum(1 for val in p35_27.values() if v3(val) == e) for e in sorted(set(v3(val) for val in p35_27.values()))}
    check(vh35 == {0: 26, 1: 14, 2: 8}, "Q27_35_v3_hist", counts)

    total_closed = 0
    for m, mn, mp, lo, exp_len, exp_sp in [
        (34, 729, 243, 68, 52, (17, 17, 18)),
        (33, 19683, 6561, 66, 54, (18, 18, 18)),
        (32, 1594323, 531441, 64, 56, (18, 19, 19)),
        (31, 43046721, 14348907, 62, 58, (19, 19, 20)),
        (30, 1162261467, 387420489, 60, 60, (20, 20, 20)),
        (29, 31381059609, 10460353203, 58, 62, (20, 21, 21)),
        (28, 847288609443, 282429536481, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, val) for k, val in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)
        total_closed += len(pn)
    check(total_closed == 406, "septuple_frozen_406", counts)

    # 5. Truncation checks 0..119 mod 3^106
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
        34: (48, (70, 119), (14, 17, 17), {104: 36, 105: 12}),
        33: (52, (68, 119), (17, 17, 18), {101: 22, 102: 21, 103: 8, 104: 1}),
        32: (54, (66, 119), (18, 18, 18), {98: 36, 99: 13, 100: 4, 101: 1}),
        31: (56, (64, 119), (18, 19, 19), {94: 32, 95: 18, 96: 3, 97: 2, 98: 1}),
        30: (58, (62, 119), (19, 19, 20), {91: 24, 92: 18, 93: 10, 94: 6}),
        29: (60, (60, 119), (20, 20, 20), {88: 42, 89: 18}),
        28: (62, (58, 119), (20, 21, 21), {85: 35, 86: 21, 87: 2, 88: 4}),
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

    # 6. B_22 = 3^22 final defect-free ceiling mod 3^109 & first defect mod 3^110
    B22, P0_22, F22 = lift_block_polys(12, 22, MOD_B22, 10)
    s1_22 = (B22 * F22[1]) % MOD_B22
    d22 = (s1_22 - B22 * B22 * F22[2]) % MOD_B22
    if mutate == 3:
        d22 = (d22 + 1) % MOD_B22
    check(B22 == 31381059609, "B22_exact", counts)
    check(P0_22 % MOD_Y == 593755562780307170153777800473088827522401777841299, "B22_P0_mod3p109", counts)
    check(s1_22 % MOD_Y == 5826693174469775547527065943115532477066072024208394, "B22_S1_mod3p109", counts)
    check(d22 % MOD_Y == 0 and d22 % (3 ** 110) == 20288351481136358057581328834353447021191164711091366, "B22_ceiling_mod3p110", counts)
    check(v3(d22) == 109 and (d22 // (3 ** 109)) % 3 == 2, "B22_defect_v3_109", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
