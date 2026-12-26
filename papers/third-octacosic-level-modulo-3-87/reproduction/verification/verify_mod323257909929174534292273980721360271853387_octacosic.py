"""Pure-integer and Fraction verifier for the third octacosic expansion modulo 3^87.

Checks the third octacosic layer m = 28 (c[28] = 20*3^81 mod 3^84, c[29] = 0),
the 34-entry burst in Q_27(sigma)^28 mod 27 (52/58 on [56,113], split (17,17,18),
6 remaining gaps {62,63,64,68,105,106}, deserts at 20/24 and 22/24),
singleton-gap near-closure of Q_729(sigma)^27 mod 729 (57/58 on [54,111],
split (20,19,18), 4 entries at v_3 = 5 {82,106,110,111}, only gap {56}),
truncation and omission counts on 0..119, boundary terms T_k and q_k for
77 <= k <= 88, and the B_18 = 3^18 block-shift engine through mod 3^90.

Read-only, standard library only, deterministic under -I -B and -I -B -O.
Optional adversarial mode: --mutate {1,2,3} exits with status 1 on mismatch.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 87
MOD_D = 3 ** 84
MOD_PREV = 3 ** 86
MOD_CHK = 3 ** 89
MOD_CHK2 = 3 ** 90
B_18 = 3 ** 18
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

PASSED = 0
FAILED = 0


def check(name, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL {name}: got={got} expected={expected}")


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
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]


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
    d = (91 // r_start) + 1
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
        v1 = f1[0]
        v2 = f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1 = pow(v1, -1, mod)
        iv2 = pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
        levels[k + 1] = (3 * Bk, P0, F[:])
    return levels


def main():
    mutate = None
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mutate = sys.argv[2]
    elif len(sys.argv) != 1:
        print("Usage: verify_...py [--mutate {1,2,3}]")
        sys.exit(2)

    check("MOD_Y", MOD_Y, 323257909929174534292273980721360271853387)
    check("MOD_D", MOD_D, 11972515182562019788602740026717047105681)
    check("MOD_PREV", MOD_PREV, 107752636643058178097424660240453423951129)
    check("B_18", B_18, 387420489)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    exp_boundary = {
        77: (235775155719876288493553669850937782096726, 4366206587405116453584327219461810779569),
        78: (236713103106530286081016222567556066232120, 4383575983454264557055855973473260485780),
        79: (218445026671135014003024753217233804598989, 10031535862968695338801828406270260675044),
        80: (210184155427199902955470324913477049188622, 3892299174577775980656857868768093503493),
        81: (111743475037245518026958906916025772986356, 2069323611800842926425164942889366166414),
        82: (299312879564050494715068500667926177642025, 11529088694318982018654490396097897212878),
        83: (202202478638825223096401831562332351118168, 3744490345163430057340774658561710205892),
        84: (55871737518622759013479453458012886493178, 1034661805900421463212582471444683083207),
        85: (155642697373306257251835620347321612373853, 8868529764860755398964992612382997856060),
        86: (215505273286116356194849320480906847902258, 3990838394187339929534246675572349035227),
        87: (0, 0),
        88: (0, 0),
    }
    for k, (et, eq) in exp_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    c = {}
    for m in range(1, 35):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    check("c25", c[25], 5114104395498007165708596448608512915487)
    check("c26", c[26], 1784654755150991518557152834343739074738)
    check("c27", c[27], 4762728947795590862407125662205684033810)
    c28_exp = 8868529764860755398964992612382997856060
    if mutate == "1":
        c28_exp += 1
    check("c28", c[28], c28_exp)
    check("c28_eq_20_3p81", c[28], 20 * (3 ** 81))
    check("c29_zero", c[29], 0)
    check("u25", (c[25] // (3 ** 74)) % 59049, 25223)
    check("u26", (c[26] // (3 ** 77)) % 2187, 326)
    check("u27", (c[27] // (3 ** 78)) % 729, 290)
    check("u28", (c[28] // (3 ** 81)) % 27, 20)
    check("rat_c28_lead", Fraction(20, 1) * Fraction(3 ** 81, 3 ** 84), Fraction(20, 27))

    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    Q28_27 = poly_pow_dict(Q_dict, 28, 27)
    check("Q28_mod27_count", len(Q28_27), 52)
    check("Q28_mod27_span", (min(Q28_27), max(Q28_27)), (56, 113))
    check("Q28_mod27_split", tuple(sum(1 for k in Q28_27 if k % 3 == r) for r in (0, 1, 2)), (17, 17, 18))
    check("Q28_mod27_v3_counts", tuple(sum(1 for v in Q28_27.values() if v3(v) == e) for e in range(3)), (9, 9, 34))
    gaps_28_exp = [62, 63, 64, 68, 105, 106]
    if mutate == "2":
        gaps_28_exp = [62, 63, 64, 68, 105]
    check("Q28_mod27_gaps", sorted(k for k in range(56, 114) if k not in Q28_27), gaps_28_exp)
    check("Q28_mod27_desert_L_len", sum(1 for k in Q28_27 if 59 <= k <= 82), 20)
    check("Q28_mod27_desert_R_len", sum(1 for k in Q28_27 if 86 <= k <= 109), 22)

    Q27_729 = poly_pow_dict(Q_dict, 27, 729)
    check("Q27_mod729_count", len(Q27_729), 57)
    check("Q27_mod729_span", (min(Q27_729), max(Q27_729)), (54, 111))
    check("Q27_mod729_split", tuple(sum(1 for k in Q27_729 if k % 3 == r) for r in (0, 1, 2)), (20, 19, 18))
    check("Q27_mod729_v3_counts", tuple(sum(1 for v in Q27_729.values() if v3(v) == e) for e in range(6)), (3, 2, 12, 26, 10, 4))
    check("Q27_mod729_v3_5", sorted(k for k, v in Q27_729.items() if v3(v) == 5), [82, 106, 110, 111])
    check("Q27_mod729_gaps", sorted(k for k in range(54, 112) if k not in Q27_729), [56])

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

    d_full = build_d(29)
    d_28 = build_d(28)
    d_27 = build_d(27)
    d_26 = build_d(26)

    diff_29 = [(d_full[k] - d_28[k]) % MOD_D for k in range(N_SERIES)]
    check("omit29_count", sum(1 for v in diff_29 if v != 0), 0)

    diff_28 = [(d_full[k] - d_27[k]) % MOD_D for k in range(N_SERIES)]
    nz_28 = [k for k, v in enumerate(diff_28) if v != 0]
    check("omit28_count", len(nz_28), 54)
    check("omit28_span", (min(nz_28), max(nz_28)), (56, 119))
    check("omit28_split", tuple(sum(1 for k in nz_28 if k % 3 == r) for r in (0, 1, 2)), (20, 12, 22))
    check("omit28_v3_counts", tuple(sum(1 for k in nz_28 if v3(diff_28[k]) == e) for e in (81, 82, 83)), (21, 23, 10))

    diff_27_28 = [(d_full[k] - d_26[k]) % MOD_D for k in range(N_SERIES)]
    nz_27_28 = [k for k, v in enumerate(diff_27_28) if v != 0]
    check("omit27_28_count", len(nz_27_28), 66)
    check("omit27_28_span", (min(nz_27_28), max(nz_27_28)), (54, 119))
    check("omit27_28_split", tuple(sum(1 for k in nz_27_28 if k % 3 == r) for r in (0, 1, 2)), (22, 22, 22))
    check("omit27_28_v3_counts", tuple(sum(1 for k in nz_27_28 if v3(diff_27_28[k]) == e) for e in range(78, 83)), (33, 21, 9, 2, 1))

    levels = lift_block_polys(12, 18, MOD_CHK2)
    B, P0, F = levels[18]
    s1 = (B * F[1]) % MOD_CHK2
    b2e2 = (B * B * F[2]) % MOD_CHK2
    defect = (s1 - b2e2) % MOD_CHK2
    exp_s1 = 12640312971918373846260190702087946316555
    if mutate == "3":
        exp_s1 += 3
    check("B18_size", B, B_18)
    check("P0_B18_mod3p87", P0 % MOD_Y, 101160853760679814964122247906394198679034)
    check("B18_S1_mod3p87", s1 % MOD_Y, exp_s1)
    check("B18_b2e2_mod3p87", b2e2 % MOD_Y, exp_s1)
    check("B18_defect_mod3p89", defect % MOD_CHK, 0)
    check("B18_defect_mod3p90", defect, 2 * MOD_CHK)

    print(f"PASSED={PASSED}")
    print(f"FAILED={FAILED}")
    if FAILED != 0:
        print("VERIFY_STATUS=FAIL")
        sys.exit(1)
    print("VERIFY_STATUS=PASS")


if __name__ == "__main__":
    main()
