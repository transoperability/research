#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Tritriacontic Debut Modulo 3^101:
  Activation of Q_3(sigma)^33 (10/54 window [66,119], 15 untruncated terms),
  Triple-Gap Closure of Q_243(sigma)^32 (56/56 window [64,119]),
  and Quintuple Window Closure Under the B_21 Engine

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

CLI usage:
  verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py
  verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py --mutate {1,2,3}
  verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py --negative
"""
import math
import sys

MOD_Y = 3 ** 101
MOD_D = 3 ** 98
MOD_PREV = 3 ** 100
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


def poly_mul_dict(a, b, mod, max_deg=N_SERIES - 1):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if max_deg is None or idx <= max_deg:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_dict(a, e, mod, max_deg=N_SERIES - 1):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod, max_deg=max_deg)
        base = poly_mul_dict(base, base, mod, max_deg=max_deg)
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
    return 3 ** r_target, P0, F


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 2 and argv[1] == "--negative":
        return 1
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    sys.stderr.write(
        "USAGE: verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py "
        "[--mutate {1,2,3} | --negative]\n"
    )
    sys.exit(2)


def main():
    mutate = parse_args(sys.argv)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 1546132562196033993109383389296863818106322566003, "MOD_Y_exact", counts)
    check(MOD_D == 57264168970223481226273458862846808078011946889, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 90..102
    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_T = {
        90: 1148722197050296183221270387863849992132215268686,
        91: 986198787448934890138746675398513852333303446857,
        92: 1126404794206695902548266084508828000323729283593,
        93: 920232838801327959623859493248628747097270175315,
        94: 516791450830041540449455536157296502531194236739,
        95: 346412874017401306183629565960431308126245110810,
        96: 1168613226021968079839876882719577453740169730957,
        97: 1533407191313762108392433731771786749644542133361,
        98: 477201408085195676885612157190390067316766224075,
        99: 572641689702234812262734588628468080780119468890,
        100: 1374340055285363549430563012708323393872286725336,
        101: 1030755041464022662072922259531242545404215044002,
        102: 0,
    }
    exp_q = {
        90: 21272633278709188578171673849330555409855838309,
        91: 46895024993425349689780186383247734637770852090,
        92: 49491432525976479549215730996401700341297256474,
        93: 45673433351802999124689683010101714170436902617,
        94: 38202296537519917288126646767669635567361422273,
        95: 6415053222544468633030177147415394594930465015,
        96: 50273070152185223573134449481785949478638746240,
        97: 57028513953885112990774391130900936439830827766,
        98: 37469147597800549444351769379393590470797940557,
        99: 10604475735226570597458047937564223718150360535,
        100: 25450741764543769433899315050154136923560865284,
        101: 19088056323407827075424486287615602692670648963,
        102: 0,
    }
    if mutate == 1:
        T[101] = (T[101] + 1) % MOD_Y
    for k, val in exp_T.items():
        check(T[k] == val, f"T_{k}", counts)
    for k, val in exp_q.items():
        check(q[k] == val, f"q_{k}", counts)

    # 3. Catalan coefficients m = 28..35 mod 3^98
    c = {}
    for m in range(1, 36):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check(c[28] == 49068344680469685192661697731590158996627451675, "c_28", counts)
    check(c[29] == 14884290737537015811289869414914766547018147605, "c_29", counts)
    check(c[30] == 9502166262368085435521393663304385191130310865, "c_30", counts)
    check(c[31] == 56644483556889253644035169641803960436869004010, "c_31", counts)
    check(c[32] == 15788886094670671778437538040373399758134981241, "c_32", counts)
    check(c[33] == 19088056323407827075424486287615602692670648963, "c_33_active", counts)
    check(c[34] == 0 and c[35] == 0, "c_34_35_zero", counts)
    check(v3(c[33]) == 97 and (c[33] // (3 ** 97)) % 3 == 1, "c_33_unit_mod3", counts)

    # 4. Active layers
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    p33 = poly_pow_dict(Q_dict, 33, 3)
    exp_p33 = [(66, 1), (69, 1), (72, 2), (75, 2), (78, 1), (93, 2), (96, 2), (99, 1), (102, 1), (105, 2)]
    if mutate == 2:
        exp_p33 = exp_p33[:-1]
    check(sorted(p33.items()) == exp_p33, "Q3_33_entries", counts)
    check(len(p33) == 10 and min(p33) == 66 and max(p33) == 105, "Q3_33_span", counts)
    check(tuple(sum(1 for k in p33 if k % 3 == r) for r in (0, 1, 2)) == (10, 0, 0), "Q3_33_frobenius_split", counts)
    check(all(p33[k + 27] == (2 * p33[k]) % 3 for k in (66, 69, 72, 75, 78)), "Q3_33_shift27_symmetry", counts)

    # Untruncated Q_3(sigma)^33 mod 3 (15 entries total, 5 beyond window [66,119])
    Q3_base = {2: 1, 3: 2, 4: 2}
    p33_full = sorted(poly_pow_dict(Q3_base, 33, 3, max_deg=None).items())
    exp_p33_full = exp_p33[:10] if mutate == 2 else [
        (66, 1), (69, 1), (72, 2), (75, 2), (78, 1),
        (93, 2), (96, 2), (99, 1), (102, 1), (105, 2),
        (120, 2), (123, 2), (126, 1), (129, 1), (132, 2),
    ]
    check(p33_full == exp_p33_full and len(p33_full) == 15, "Q3_33_untruncated_15", counts)

    p32 = poly_pow_dict(Q_dict, 32, 243)
    p32_prev = poly_pow_dict(Q_dict, 32, 81)
    new32 = sorted((k, v) for k, v in p32.items() if k not in p32_prev)
    check(new32 == [(87, 81), (105, 81), (113, 81)], "Q243_32_triple_closure", counts)
    check(len(p32) == 56 and min(p32) == 64 and max(p32) == 119, "Q243_32_full_56", counts)
    check(tuple(sum(1 for k in p32 if k % 3 == r) for r in (0, 1, 2)) == (18, 19, 19), "Q243_32_split", counts)
    check(tuple(sum(1 for v in p32.values() if v3(v) == e) for e in range(5)) == (20, 19, 14, 0, 3), "Q243_32_v3", counts)
    check([k for k in range(64, 120) if k not in p32] == [], "Q243_32_zero_gaps", counts)

    for m, mn, mp, lo, exp_len, exp_sp in [
        (31, 6561, 2187, 62, 58, (19, 19, 20)),
        (30, 177147, 59049, 60, 60, (20, 20, 20)),
        (29, 4782969, 1594323, 58, 62, (20, 21, 21)),
        (28, 129140163, 43046721, 56, 64, (21, 21, 22)),
    ]:
        pn = poly_pow_dict(Q_dict, m, mn)
        pp = poly_pow_dict(Q_dict, m, mp)
        check(sorted((k, v) for k, v in pn.items() if k not in pp) == [], f"Q{mn}_{m}_zero_new", counts)
        check(len(pn) == exp_len and min(pn) == lo and max(pn) == 119, f"Q{mn}_{m}_full_{exp_len}", counts)
        check(tuple(sum(1 for k in pn if k % 3 == r) for r in (0, 1, 2)) == exp_sp, f"Q{mn}_{m}_split", counts)

    # 5. Independent d_direct = ((y - gamma) mod 3^101) // 27 comparison and truncation checks
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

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
        32: (36, (66, 113), (12, 12, 12), {97: 36}),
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
        err = [(d_direct[k] - partial[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k in range(N_SERIES) if err[k] != 0]
        sp = tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2))
        span = (min(nz), max(nz)) if nz else None
        vh = {}
        for k in nz:
            e = v3(err[k])
            vh[e] = vh.get(e, 0) + 1
        check(len(nz) == ecnt and span == espan, f"trunc_m{m_max}_direct_span", counts)
        check(sp == esplit and dict(sorted(vh.items())) == ev3, f"trunc_m{m_max}_direct_v3", counts)

    # 6. Carried-over B_21 = 3^21 engine verification
    B21, P0_21, F21 = lift_block_polys(12, 21, MOD_B21)
    s1_21 = (B21 * F21[1]) % MOD_B21
    d21 = (s1_21 - B21 * B21 * F21[2]) % MOD_B21
    if mutate == 3:
        d21 = (d21 + 1) % MOD_B21
    check(B21 == 10460353203, "B21_exact", counts)
    check(P0_21 % MOD_Y == 873816953942898078476400676951413352783417728962, "B21_P0_mod3p101", counts)
    check(s1_21 % MOD_Y == 891024761039258199538891966088983989371979037005, "B21_S1_mod3p101", counts)
    check(d21 % MOD_Y == 0 and v3(d21) == 104 and (d21 // (3 ** 104)) % 3 == 2, "B21_defect_v3_104", counts)

    print(f"MOD_Y={MOD_Y} MOD_D={MOD_D}")
    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    print(f"VERIFY_STATUS={'PASS' if counts[1] == 0 else 'FAIL'}")
    sys.exit(0 if counts[1] == 0 else 1)


if __name__ == "__main__":
    main()
