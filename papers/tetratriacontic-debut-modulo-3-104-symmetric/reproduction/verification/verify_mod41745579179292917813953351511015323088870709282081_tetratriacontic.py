#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Tetratriacontic Debut Modulo 3^104:
  Symmetric 30/52 Twin-Block Emergence of Q_3(sigma)^34 (Split (10,10,10)),
  Balanced (18,18,18) 54/120 Truncation at m <= 32, and
  Final B_21 Engine Closure Across m = 28..32

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero math imports, zero floating-point operations, zero assertions,
zero eval/exec, zero file writes. Deterministic under -I -B and -I -B -O.

CLI flags:
  --skip-b          Skip the B_21 = 3^21 harmonic block engine check.
  --negative        Run an explicit negative sanity check (expects rc=1, FAILED=1).
  --mutate {1,2,3}  Run single-defect mutation tests (expects rc=1, FAILED=1):
                      1: perturb T_103 by +1 modulo 3^104
                      2: drop the final entry of expected Q_3(sigma)^34 mod 3
                      3: perturb B_21 quadratic defect d_21 by +1 modulo 3^106
                    (Unknown arguments or invalid --mutate values exit with rc=2.)
"""
from fractions import Fraction
import sys

MOD_Y = 3 ** 104
MOD_D = 3 ** 101
MOD_PREV = 3 ** 103
MOD_B21 = 3 ** 106
MOD_Y_NEXT = 3 ** 105
MOD_D_NEXT = 3 ** 102
N_SERIES = 120
N_NEXT = 138
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)
INV2_NEXT = pow(2, -1, MOD_Y_NEXT)
INV2_D_NEXT = pow(2, -1, MOD_D_NEXT)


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


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def catalan(n):
    c = 1
    for i in range(n):
        c = c * (2 * (2 * i + 1)) // (i + 2)
    return c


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


def sqrt_series_mod(rhs, N, mod):
    """Independent quadratic Hensel lift of y(sigma)^2 == rhs(sigma) with y[0] = 1."""
    inv2 = pow(2, -1, mod)
    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % mod
        y[k] = ((rhs[k] - conv) * inv2) % mod
    return y


def pow_gamma_series(two_p, N, mod):
    """Exact coefficients of gamma(sigma)^p = (1 + sigma/2)^(p/2) modulo mod."""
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


def poly_mul_list(a, b, N, mod):
    out = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0 or i > N:
            continue
        lim = min(len(b), N + 1 - i)
        for j in range(lim):
            out[i + j] = (out[i + j] + ai * b[j]) % mod
    return out


def poly_mul_dict(a, b, mod, n_limit=N_SERIES):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if idx < n_limit:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_dict(a, e, mod, n_limit=N_SERIES):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod, n_limit=n_limit)
        base = poly_mul_dict(base, base, mod, n_limit=n_limit)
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
                    out[i - k] = (out[i - k] + pi * comb_int(i, k) * sp) % mod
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


def parse_args(argv):
    skip_b = False
    negative = False
    mutate = 0
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--skip-b":
            skip_b = True
            i += 1
        elif arg == "--negative":
            negative = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                print("ERROR: --mutate requires an argument in {1, 2, 3}")
                sys.exit(2)
            val = argv[i + 1]
            if val not in ("1", "2", "3"):
                print(f"ERROR: invalid --mutate value: {val!r} (expected 1, 2, or 3)")
                sys.exit(2)
            mutate = int(val)
            i += 2
        else:
            print(f"ERROR: unknown argument: {arg!r}")
            sys.exit(2)
    return skip_b, negative, mutate


def main():
    skip_b, negative, mutate = parse_args(sys.argv[1:])
    counts = [0, 0]

    # 1. Exact moduli & pure-Fraction sanity check
    check(MOD_Y == 41745579179292917813953351511015323088870709282081, "MOD_Y_exact", counts)
    check(MOD_D == 1546132562196033993109383389296863818106322566003, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)
    check(Fraction(MOD_Y, MOD_D) == Fraction(27, 1), "MOD_ratio_Fraction", counts)

    # 2. Hensel boundary terms 90..105 & exact divisibility by 27
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    check(all(T[k] % 27 == 0 for k in range(N_SERIES + 1)), "T_div_27_exact", counts)

    # Independent y(sigma) and d_exact(sigma) = (y(sigma) - gamma(sigma)) / 27
    gam = pow_gamma_series(1, N_SERIES - 1, MOD_Y)
    gam_sq = poly_mul_list(gam, gam, N_SERIES - 1, MOD_Y)
    expected_gam_sq = [1, INV2] + [0] * (N_SERIES - 2)
    check(gam_sq == expected_gam_sq, "gamma_sq_exact", counts)

    rhs = [(expected_gam_sq[k] + T[k]) % MOD_Y for k in range(N_SERIES)]
    y_exact = sqrt_series_mod(rhs, N_SERIES - 1, MOD_Y)
    check(poly_mul_list(y_exact, y_exact, N_SERIES - 1, MOD_Y) == rhs, "y_sq_equals_gamma_sq_plus_T", counts)
    check(all((y_exact[k] - gam[k]) % 27 == 0 for k in range(N_SERIES)), "y_minus_gamma_div_27_exact", counts)
    d_exact = [((y_exact[k] - gam[k]) // 27) % MOD_D for k in range(N_SERIES)]

    exp_T = {
        90: 32071373440970976045408938173801126354258666588746,
        91: 4078463911841002876357513453992241488545948578863,
        92: 38233586286911511737173467427633559634875470867665,
        93: 10197028211977531918280159829029811655735205571333,
        94: 28347177570358653416418356543500845228445000424793,
        95: 18900003620369809223496230237522797125402115902846,
        96: 24360601658962477976480627722172534725335008221002,
        97: 27817660748646339991251951349818471657452025755412,
        98: 2023333970281229669994995546487253885423088790078,
        99: 2118774251898268805372117977925331898886442034893,
        100: 27658593612617941432290080630755008301679770347387,
        101: 39684069096364872489807506991952837998062279194077,
        102: 1546132562196033993109383389296863818106322566003,
        103: 32468783806116713855297051175234140180232773886063,
        104: 0,
        105: 0,
    }
    exp_q = {
        90: 593914322980944000840906262477798636189975307199,
        91: 848593390576554086857608610463103047729938108536,
        92: 1481095656781563510206052202567571902291595928699,
        93: 961900136875378698745065024815650643418628052841,
        94: 1298014013882436504266142741750299413283624253831,
        95: 350000067043885355990670930324496243063002146349,
        96: 451122252943749592157048661521713606024722374463,
        97: 515141865715672962800962062033675401063926402878,
        98: 37469147597800549444351769379393590470797940557,
        99: 812302841318355307765286472017419536810317616981,
        100: 1285262459109460356411915410032783914639823696842,
        101: 1507956449549218338958534416721632612720981268077,
        102: 801698365583128737167828424079855313092167256446,
        103: 1374340055285363549430563012708323393872286725336,
        104: 0,
        105: 0,
    }
    if mutate == 1:
        T[103] = (T[103] + 1) % MOD_Y
    for k, val in exp_T.items():
        check(T[k] == val, f"T_{k}", counts)
    for k, val in exp_q.items():
        check(q[k] == val, f"q_{k}", counts)

    # Low-degree finite polynomials and v_3(q_k) profile
    check(sorted((k, q[k] % 3) for k in range(2, N_SERIES) if q[k] % 3 != 0) == [(2, 1), (3, 2), (4, 2)], "Q_3_poly_exact", counts)
    check(sorted((k, q[k] % 9) for k in range(2, N_SERIES) if q[k] % 9 != 0) == [(2, 1), (3, 2), (4, 2), (5, 6)], "Q_9_poly_exact", counts)
    check(sorted((k, q[k] % 81) for k in range(2, N_SERIES) if q[k] % 81 != 0) == [(2, 10), (3, 47), (4, 47), (5, 51), (6, 54)], "Q_81_poly_exact", counts)
    check(v3(q[5]) == 1 and v3(q[6]) == 3 and v3(q[9]) == 6, "v3_q_growth", counts)

    # 3. Catalan coefficients m = 28..35 mod 3^101
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    c35_num = (3 ** (3 * 35 - 3)) * catalan(34)
    check(v3(c35_num) == 103 and v3(catalan(34)) == 1, "c_35_v3_103", counts)

    check(c[28] == 507181696442257535002849368634364623620723026787, "c_28", counts)
    check(c[29] == 472997642499324865621477540317689231171113722717, "c_29", counts)
    check(c[30] == 9502166262368085435521393663304385191130310865, "c_30", counts)
    check(c[31] == 858342849140017990811863593721659273529036260456, "c_31", counts)
    check(c[32] == 1046543927558693333851359797571615945162350025243, "c_32", counts)
    check(c[33] == 591729746025642639338159074916083683472790117853, "c_33", counts)
    check(c[34] == 515377520732011331036461129765621272702107522001, "c_34_debut", counts)
    check(c[35] == 0, "c_35_zero", counts)
    c34_unit = (c[34] // (3 ** 100)) % 3
    if negative:
        c34_unit = (c34_unit + 1) % 3
    check(v3(c[34]) == 100 and c34_unit == 1, "c_34_unit_mod3", counts)

    # 4. Active layers on 0 <= k <= 119
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p34 = poly_pow_dict(Q_dict, 34, 3)
    exp_p34 = [
        (68, 1), (69, 2), (70, 2), (71, 1), (72, 2),
        (73, 2), (74, 2), (75, 1), (76, 1), (77, 2),
        (78, 1), (79, 1), (80, 1), (81, 2), (82, 2),
        (95, 2), (96, 1), (97, 1), (98, 2), (99, 1),
        (100, 1), (101, 1), (102, 2), (103, 2), (104, 1),
        (105, 2), (106, 2), (107, 2), (108, 1), (109, 1),
    ]
    if mutate == 2:
        exp_p34 = exp_p34[:-1]
    check(sorted(p34.items()) == exp_p34, "Q3_34_exact_30", counts)
    check(tuple(sum(1 for k in p34 if k % 3 == r) for r in (0, 1, 2)) == (10, 10, 10), "Q3_34_split_10_10_10", counts)
    check(all(p34[k + 27] == (2 * p34[k]) % 3 for k in range(68, 83)), "Q3_34_shift27_negation", counts)

    # Frobenius algebraic proof of the twin-block shift-negation law
    q3_7 = poly_pow_dict(Q_dict, 7, 3)
    frob_factor = {54: 1, 81: 2, 108: 2}
    p34_frob = poly_mul_dict(frob_factor, q3_7, 3)
    check(p34 == p34_frob and min(q3_7) == 14 and max(q3_7) == 28, "Q3_34_frobenius_proof", counts)

    p33 = poly_pow_dict(Q_dict, 33, 81)
    p33_prev = poly_pow_dict(Q_dict, 33, 27)
    new33 = sorted((k, v) for k, v in p33.items() if k not in p33_prev)
    exp_new33 = [(79, 27), (85, 27), (88, 27), (89, 27), (91, 54), (109, 27), (113, 54)]
    check(new33 == exp_new33, "Q81_33_new_7", counts)
    check(tuple(sum(1 for k, _ in new33 if k % 3 == r) for r in (0, 1, 2)) == (0, 5, 2), "Q81_33_new_split_052", counts)
    check(len(p33) == 50 and min(p33) == 66 and max(p33) == 119, "Q81_33_span", counts)
    check(tuple(sum(1 for k in p33 if k % 3 == r) for r in (0, 1, 2)) == (18, 17, 15), "Q81_33_split", counts)
    check(tuple(sum(1 for v in p33.values() if v3(v) == e) for e in range(4)) == (10, 18, 15, 7), "Q81_33_v3", counts)
    check([k for k in range(66, 120) if k not in p33] == [92, 103, 107, 110], "Q81_33_gaps_4", counts)

    for m, mn, mp, lo, exp_len, exp_sp in [
        (32, 6561, 2187, 64, 56, (18, 19, 19)),
        (31, 177147, 59049, 62, 58, (19, 19, 20)),
        (30, 4782969, 1594323, 60, 60, (20, 20, 20)),
        (29, 129140163, 43046721, 58, 62, (20, 21, 21)),
        (28, 3486784401, 1162261467, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, v) for k, v in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)

    # 5. Truncation checks against INDEPENDENT d_exact = (y - gamma)/27 on 0..119 mod 3^101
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

    d_sum_34 = [0] * N_SERIES
    for m in range(1, 35):
        tm = terms[m]
        for k in range(N_SERIES):
            d_sum_34[k] = (d_sum_34[k] + tm[k]) % MOD_D
    check(d_sum_34 == d_exact, "d_exact_equals_sum_m34", counts)

    exp_trunc = {
        34: (0, None, (0, 0, 0), {}),
        33: (22, (68, 116), (12, 0, 10), {100: 22}),
        32: (54, (66, 119), (18, 18, 18), {97: 36, 98: 13, 99: 4, 100: 1}),
        31: (56, (64, 119), (18, 19, 19), {93: 32, 94: 18, 95: 3, 96: 2, 97: 1}),
        30: (58, (62, 119), (19, 19, 20), {90: 24, 91: 18, 92: 10, 93: 3, 94: 1, 95: 1, 96: 1}),
        29: (60, (60, 119), (20, 20, 20), {87: 42, 88: 18}),
        28: (62, (58, 119), (20, 21, 21), {84: 35, 85: 21, 86: 2, 87: 4}),
    }
    for m_max, (ecnt, espan, esplit, ev3) in exp_trunc.items():
        partial = [0] * N_SERIES
        for m in range(1, m_max + 1):
            tm = terms[m]
            for k in range(N_SERIES):
                partial[k] = (partial[k] + tm[k]) % MOD_D
        err = [(d_exact[k] - partial[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k in range(N_SERIES) if err[k] != 0]
        sp = tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2))
        span = (min(nz), max(nz)) if nz else None
        vh = {}
        for k in nz:
            e = v3(err[k])
            vh[e] = vh.get(e, 0) + 1
        check(len(nz) == ecnt and span == espan, f"trunc_m{m_max}_span", counts)
        check(sp == esplit and dict(sorted(vh.items())) == ev3, f"trunc_m{m_max}_v3", counts)

    # 6. Verified next-layer preview checks (mod 3^105 / 3^102)
    S_next = hensel_S_mod(N_NEXT, MOD_Y_NEXT)
    Q_next = {}
    for k in range(2, N_NEXT):
        tk = (pow(3, k - 1, MOD_Y_NEXT) * S_next[k] * INV2_NEXT) % MOD_Y_NEXT
        qk = ((tk // 27) * INV2_D_NEXT) % MOD_D_NEXT
        if qk != 0:
            Q_next[k] = qk
    p34_9 = poly_pow_dict(Q_next, 34, 9, n_limit=N_NEXT)
    gaps_3_109 = [k for k in range(68, 110) if k not in p34]
    check(len(p34_9) == 64 and min(p34_9) == 68 and max(p34_9) == 137, "next_Q9_34_64_on_68_137", counts)
    check([k for k in gaps_3_109 if k not in p34_9] == [83, 92, 93, 94], "next_Q9_34_surviving_4_in_109", counts)
    p33_243 = poly_pow_dict(Q_next, 33, 243, n_limit=N_SERIES)
    check([k for k in range(66, 120) if k not in p33_243] == [92, 110], "next_Q243_33_gaps_2", counts)
    check(p33_243.get(103) == 162 and p33_243.get(107) == 162, "next_Q243_33_closes_103_107", counts)

    # 7. Final B_21 = 3^21 engine verification (skippable with --skip-b)
    if skip_b:
        print("B21_STATUS=SKIPPED")
    else:
        B21, P0_21, F21 = lift_block_polys(12, 21, MOD_B21)
        s1_21 = (B21 * F21[1]) % MOD_B21
        d21 = (s1_21 - B21 * B21 * F21[2]) % MOD_B21
        if mutate == 3:
            d21 = (d21 + 1) % MOD_B21
        check(B21 == 10460353203, "B21_exact", counts)
        check(P0_21 % MOD_Y == 24065805386883407975117151516404370624378256219007, "B21_P0_mod3p104", counts)
        check(s1_21 % MOD_Y == 7075555009823394171976425523276439261797269301017, "B21_S1_mod3p104", counts)
        check(d21 % MOD_Y == 0 and v3(d21) == 104 and (d21 // (3 ** 104)) % 3 == 2, "B21_defect_v3_104", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
