#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Third Tetratriacontic Level Modulo 3^106 (0 <= k <= 119) Under the B_22 Engine:
  Septuple Layer Closure (406/406) via (2,2,2) Completion of Q_27(sigma)^34
  and Twin-Gap Closure of Q_729(sigma)^33

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

CLI:
  python3 -I -B verify_..._tetratriacontic.py              # full exact verification
  python3 -I -B verify_..._tetratriacontic.py --mutate N   # negative control N in {1,2,3}
"""
import math
import sys

MOD_Y = 3 ** 106
MOD_D = 3 ** 103
MOD_PREV = 3 ** 105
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


def poly_mul(a, b, N, mod):
    out = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), N + 1 - i)
        for j in range(lim):
            out[i + j] = (out[i + j] + ai * b[j]) % mod
    return out


def hensel_S_components_mod(N, mod):
    """Hensel factor (w^2 - P w + R)(w^2 + p0 w + r0) = w^4 + c3 w^3 + c2 w^2 + c1 w + c0
    with c3 = -20 + 4*sigma, c2 = 4 + 16*sigma + 2*sigma^2,
    c1 = -4*sigma^2 - 4*sigma^3, c0 = sigma^4, and P(0) = 20, R(0) = 4, p0(0) = r0(0) = 0.
    Returns (S, P, R, p0, r0, c3, c2, c1, c0) where S = (P + 2*sqrt(R))/4 with sqrt(R)(0) = 2.
    """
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
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]
    return S, P, R, p0, r0, c3, c2, c1, c0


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


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    sys.stderr.write("Usage: verify_..._tetratriacontic.py [--mutate {1,2,3}]\n")
    sys.exit(2)


def main():
    mutate = parse_args(sys.argv)
    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 375710212613636260325580163599137907799836383538729, "MOD_Y_exact", counts)
    check(MOD_D == 13915193059764305937984450503671774362956903094027, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Quartic Hensel root series S and boundary terms 90..107
    S, P, R, p0, r0, c3, c2, c1, c0 = hensel_S_components_mod(N_SERIES, MOD_Y)
    r0_R = poly_mul(r0, R, N_SERIES, MOD_Y)
    p0_R = poly_mul(p0, R, N_SERIES, MOD_Y)
    r0_P = poly_mul(r0, P, N_SERIES, MOD_Y)
    p0_P = poly_mul(p0, P, N_SERIES, MOD_Y)
    check(sum((r0_R[k] - c0[k]) % MOD_Y for k in range(N_SERIES + 1)) == 0, "quartic_factor_res_w0", counts)
    check(sum((p0_R[k] - r0_P[k] - c1[k]) % MOD_Y for k in range(N_SERIES + 1)) == 0, "quartic_factor_res_w1", counts)
    check(sum((R[k] + r0[k] - p0_P[k] - c2[k]) % MOD_Y for k in range(N_SERIES + 1)) == 0, "quartic_factor_res_w2", counts)
    check(sum((p0[k] - P[k] - c3[k]) % MOD_Y for k in range(N_SERIES + 1)) == 0, "quartic_factor_res_w3", counts)
    diff_SP = [(4 * S[k] - P[k]) % MOD_Y for k in range(N_SERIES + 1)]
    diff_SP_sq = poly_mul(diff_SP, diff_SP, N_SERIES, MOD_Y)
    check(sum((diff_SP_sq[k] - 4 * R[k]) % MOD_Y for k in range(N_SERIES + 1)) == 0, "S_defining_quadratic_exact", counts)

    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    check(sum(T[k] % 27 for k in range(2, N_SERIES + 1)) == 0, "T_div27_all_k", counts)

    exp_T = {
        90: 73816952620263893859362289684816449443129375870827,
        91: 254551938987598509760077622520084180021770204271349,
        92: 330452640541961936434846928004740821256970435842232,
        93: 260670503287735038802000268895121750188959461263819,
        94: 111838335928944489044325059565531491406186418988955,
        95: 269373478696127316107216339303614735658626371595332,
        96: 24360601658962477976480627722172534725335008221002,
        97: 361782294182989682502878763437941056368417700012060,
        98: 210751229866745818739761753101563869329776635200483,
        99: 169101090969069940061185524021986624254369279163217,
        100: 69404172791910859246243432141770331390550479629468,
        101: 290157544172122379373527616058044776531286534886563,
        102: 126782870100074787434969437922342833084718450412246,
        103: 157705521343995467297157105708280109446844901732306,
        104: 0,
        105: 41745579179292917813953351511015323088870709282081,
        106: 250473475075757506883720109066091938533224255692486,
        107: 0,
    }
    exp_q = {
        90: 8324577133961113966387823208962117726721588137214,
        91: 11671521325948792038623292335541149774474196070557,
        92: 6119493343369665489534202370458163356610563626708,
        93: 11784828072247616650510748749893697370162886014862,
        94: 9028676824862606469813059688234618503815237083846,
        95: 4988397753631987335318821098215087697381969844358,
        96: 451122252943749592157048661521713606024722374463,
        97: 6699672114499808935238495619221130673489216666890,
        98: 10860397082970038501210035494457440317215055902578,
        99: 10089098214494559266421586807798602445448253012999,
        100: 1285262459109460356411915410032783914639823696842,
        101: 12330884384921456290724218141799679339465239230098,
        102: 2347830927779162730277211813376719131198489822449,
        103: 2920472617481397542539946402005187211978609291339,
        104: 0,
        105: 7730662810980169965546916946484319090531612830015,
        106: 4638397686588101979328150167890591454318967698009,
        107: 0,
    }
    if mutate == 1:
        T[106] = (T[106] + 1) % MOD_Y
    for k, val in exp_T.items():
        check(T[k] == val, f"T_{k}", counts)
    for k, val in exp_q.items():
        check(q[k] == val, f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..35 mod 3^103
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 9783977069618461493659149704415547532258658422805, "c_28", counts)
    check(c[29] == 6657527891283460838059011097505144503596403986729, "c_29", counts)
    check(c[30] == 7740164977242538050982438340147623475722743140880, "c_30", counts)
    check(c[31] == 858342849140017990811863593721659273529036260456, "c_31", counts)
    check(c[32] == 1046543927558693333851359797571615945162350025243, "c_32", counts)
    check(c[33] == 6776259994809778611775692632103538955898080381865, "c_33", counts)
    check(c[34] == 6699907769516147303473994686953076545127397786013, "c_34_lift", counts)
    check(c[35] == 0, "c_35_zero", counts)
    check(v3(c[34]) == 100 and (c[34] // (3 ** 100)) % 27 == 13, "c_34_unit_mod27", counts)
    check(v3((3 ** (3 * 35 - 3)) * catalan(34)) == 103, "c_35_exact_v3_103", counts)

    # 4. Active layers — septuple 100% closure (406/406) against layer modulus / 3
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p34 = poly_pow_dict(Q_dict, 34, 27)
    p34_prev = poly_pow_dict(Q_dict, 34, 9)
    new34 = sorted((k, val) for k, val in p34.items() if k not in p34_prev)
    exp_new34 = [(83, 9), (92, 18), (93, 18), (94, 18), (111, 9), (112, 9)]
    if mutate == 2:
        exp_new34 = exp_new34[:-1]
    check(new34 == exp_new34, "Q27_34_new_6", counts)
    check(tuple(sum(1 for k, _ in new34 if k % 3 == r) for r in (0, 1, 2)) == (2, 2, 2), "Q27_34_new_split_222", counts)
    check(len(p34) == 52 and min(p34) == 68 and max(p34) == 119, "Q27_34_full_52", counts)
    check(tuple(sum(1 for k in p34 if k % 3 == r) for r in (0, 1, 2)) == (17, 17, 18), "Q27_34_split", counts)
    check(tuple(sum(1 for val in p34.values() if v3(val) == e) for e in range(3)) == (30, 16, 6), "Q27_34_v3", counts)

    p33 = poly_pow_dict(Q_dict, 33, 729)
    p33_prev = poly_pow_dict(Q_dict, 33, 243)
    new33 = sorted((k, val) for k, val in p33.items() if k not in p33_prev)
    check(new33 == [(92, 486), (110, 486)], "Q729_33_twin_closure", counts)
    check(len(p33) == 54 and min(p33) == 66 and max(p33) == 119, "Q729_33_full_54", counts)
    check(tuple(sum(1 for k in p33 if k % 3 == r) for r in (0, 1, 2)) == (18, 18, 18), "Q729_33_split", counts)
    check(tuple(sum(1 for val in p33.values() if v3(val) == e) for e in range(6)) == (10, 18, 15, 7, 2, 2), "Q729_33_v3", counts)

    total_closed = len(p34) + len(p33)
    for m, mn, mp, lo, exp_len, exp_sp in [
        (32, 59049, 19683, 64, 56, (18, 19, 19)),
        (31, 1594323, 531441, 62, 58, (19, 19, 20)),
        (30, 43046721, 14348907, 60, 60, (20, 20, 20)),
        (29, 1162261467, 387420489, 58, 62, (20, 21, 21)),
        (28, 31381059609, 10460353203, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, val) for k, val in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)
        total_closed += len(pn)
    check(total_closed == 406, "septuple_total_406", counts)

    # 5. Direct comparison against exact Hensel branch y(sigma) = (1 + sigma/2 + 54*Q(sigma))^{1/2}
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        A[k] = (54 * q[k]) % MOD_Y
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    check(sum(((y[k] - gamma[k]) % MOD_Y) % 27 for k in range(N_SERIES)) == 0, "y_minus_gamma_div27_all_k", counts)
    d_exact = [((y[k] - gamma[k]) % MOD_Y) // 27 for k in range(N_SERIES)]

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
        33: (51, (68, 119), (16, 17, 18), {100: 22, 101: 21, 102: 8}),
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
        check(len(nz) == ecnt and span == espan, f"trunc_direct_m{m_max}_span", counts)
        check(sp == esplit and dict(sorted(vh.items())) == ev3, f"trunc_direct_m{m_max}_v3", counts)

    # 6. B_22 = 3^22 engine verification mod 3^106
    B22, P0_22, F22 = lift_block_polys(12, 22, MOD_B22, 10)
    s1_22 = (B22 * F22[1]) % MOD_B22
    d22 = (s1_22 - B22 * B22 * F22[2]) % MOD_B22
    if mutate == 3:
        d22 = (d22 + 1) % MOD_B22
    check(B22 == 31381059609, "B22_exact", counts)
    check(P0_22 % MOD_Y == 218045350166670909828197636873950919722565394302570, "B22_P0_mod3p106", counts)
    check(s1_22 % MOD_Y == 191039985265231642643363489128463860068526271127459, "B22_S1_mod3p106", counts)
    check(d22 % MOD_Y == 0 and v3(d22) == 109 and (d22 // (3 ** 109)) % 3 == 2, "B22_defect_v3_109", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
