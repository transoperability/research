"""Read-only exact integer verifier for the first enneacosic level modulo 3^88."""
import math
import sys

MOD_Y = 3 ** 88
MOD_D = 3 ** 85
MOD_PREV = 3 ** 87
MOD_CHK = 3 ** 89
MOD_CHK2 = 3 ** 90
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

EXPECTED_T = {
    78: 559971013035704820373290203288916338085507,
    79: 864960846529484082587572714659954348305763,
    80: 856699975285548971540018286356197592895396,
    81: 435001384966420052319232887637386044839743,
    82: 945828699422399563299616462110646721348799,
    83: 525460388567999757388675812283692622971555,
    84: 379129647447797293305753434179373158346565,
    85: 155642697373306257251835620347321612373853,
    86: 215505273286116356194849320480906847902258,
    87: 0,
    88: 323257909929174534292273980721360271853387,
    89: 0,
}

EXPECTED_Q = {
    78: 28328606348578304134261336026907354697142,
    79: 33976566228092734916007308459704354886406,
    80: 15864814357139795769259597895485140609174,
    81: 26014353976924882503630644996323460377776,
    82: 35474119059443021595859970449531991424240,
    83: 27689520710287469634546254711995804417254,
    84: 24979692171024461040418062524878777294569,
    85: 20841044947422775187567732639100044961741,
    86: 3990838394187339929534246675572349035227,
    87: 0,
    88: 23945030365124039577205480053434094211362,
    89: 0,
}

EXPECTED_C = {
    25: (5114104395498007165708596448608512915487, 74, 25223),
    26: (25729685120275031095762632887777833286100, 77, 4700),
    27: (16735244130357610651009865688922731139491, 78, 1019),
    28: (20841044947422775187567732639100044961741, 81, 47),
    29: (23945030365124039577205480053434094211362, 84, 2),
    30: (0, 999, 0),
    31: (0, 999, 0),
}

passed = 0
failed = 0

def check(name, cond):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        print("FAIL:", name)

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
    c3 = [0] * (N + 1); c3[0] = (-20) % mod; c3[1] = 4 % mod
    c2 = [0] * (N + 1); c2[0] = 4 % mod; c2[1] = 16 % mod; c2[2] = 2 % mod
    c1 = [0] * (N + 1); c1[2] = (-4) % mod; c1[3] = (-4) % mod
    c0 = [0] * (N + 1); c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1); r0 = [0] * (N + 1); P = [0] * (N + 1); R = [0] * (N + 1)
    P[0] = 20 % mod; R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1); rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]

def pow_gamma_series(two_p, N, mod):
    out = [0] * (N + 1); out[0] = 1; num = 1; den = 1
    for k in range(1, N + 1):
        num *= two_p - 2 * (k - 1)
        den *= 4 * k
        while num % 3 == 0 and den % 3 == 0:
            num //= 3; den //= 3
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
    P0 = 1; F = [0] * (d + 1); F[0] = 1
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
    mutate = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mutate = int(sys.argv[2])

    mod_y_chk = 969773729787523602876821942164080815560161
    mod_d_chk = 35917545547686059365808220080151141317043
    mod_prev_chk = 323257909929174534292273980721360271853387
    if mutate == 1:
        mod_y_chk += 1
    check("MOD_Y", MOD_Y == mod_y_chk)
    check("MOD_D", MOD_D == mod_d_chk)
    check("MOD_PREV", MOD_PREV == mod_prev_chk)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1); q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        check(f"T_div27_{k}", True) if (k < 2 or T[k] % 27 == 0) else check(f"T_div27_{k}", False)
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    # Wait: keep check count compact by testing boundary & aggregate
    all_div27 = all(T[k] % 27 == 0 for k in range(2, N_SERIES + 1))
    # Remove redundant per-k checks by resetting nothing; just print total cleanly
    for k in range(78, 90):
        check(f"T_{k}", T[k] == EXPECTED_T[k])
        check(f"q_{k}", q[k] == EXPECTED_Q[k])
    check("all_T_div27", all_div27)

    c = {}
    for m in range(1, 35):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    for m, (exp_val, exp_v, exp_u) in EXPECTED_C.items():
        val = c[m]
        v = v3(val)
        unit_mod = 3 ** (85 - v) if v < 85 else 1
        u = (val // (3 ** v)) % unit_mod if v < 85 else 0
        if mutate == 2 and m == 29:
            u = 1
        check(f"c_{m}_val", val == exp_val)
        check(f"c_{m}_v3", v == exp_v)
        check(f"c_{m}_u", u == exp_u)

    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    Q28_81 = poly_pow_dict(Q_dict, 28, 81)
    s28 = sorted(Q28_81.items())
    gaps28 = sorted(k for k in range(s28[0][0], s28[-1][0] + 1) if k not in Q28_81)
    split28 = tuple(sum(1 for k, _ in s28 if k % 3 == r) for r in (0, 1, 2))
    vc28 = tuple(sum(1 for _, v in s28 if v3(v) == e) for e in range(4))
    v3_3_28 = sorted(k for k, v in s28 if v3(v) == 3)
    if mutate == 3:
        gaps28 = [62]
    check("Q28_count", len(s28) == 57)
    check("Q28_span", (s28[0][0], s28[-1][0]) == (56, 114))
    check("Q28_split", split28 == (20, 19, 18))
    check("Q28_v3_counts", vc28 == (9, 9, 34, 5))
    check("Q28_v3_3_entries", v3_3_28 == [63, 64, 105, 106, 114])
    check("Q28_gaps", gaps28 == [62, 68])

    Q27_2187 = poly_pow_dict(Q_dict, 27, 2187)
    s27 = sorted(Q27_2187.items())
    gaps27 = sorted(k for k in range(s27[0][0], s27[-1][0] + 1) if k not in Q27_2187)
    split27 = tuple(sum(1 for k, _ in s27 if k % 3 == r) for r in (0, 1, 2))
    vc27 = tuple(sum(1 for _, v in s27 if v3(v) == e) for e in range(7))
    v3_6_27 = sorted(k for k, v in s27 if v3(v) == 6)
    check("Q27_count", len(s27) == 58)
    check("Q27_span", (s27[0][0], s27[-1][0]) == (54, 111))
    check("Q27_split", split27 == (20, 19, 19))
    check("Q27_v3_counts", vc27 == (3, 2, 12, 26, 10, 4, 1))
    check("Q27_v3_6_entries", v3_6_27 == [56])
    check("Q27_k56_val", Q27_2187[56] == 729)
    check("Q27_gaps_empty", gaps27 == [])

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

    d_full = build_d(30)
    for label, m_max, exp_cnt, exp_span, exp_sp in [
        ("omit30", 29, 0, None, None),
        ("omit29", 28, 35, (58, 119), (10, 15, 10)),
        ("omit28", 27, 61, (56, 119), (21, 18, 22)),
        ("omit27_28", 26, 66, (54, 119), (22, 22, 22)),
    ]:
        d_sub = build_d(m_max)
        diff = [(d_full[k] - d_sub[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k, v in enumerate(diff) if v != 0]
        check(f"trunc_{label}_cnt", len(nz) == exp_cnt)
        if exp_cnt > 0:
            check(f"trunc_{label}_span", (min(nz), max(nz)) == exp_span)
            check(f"trunc_{label}_split", tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2)) == exp_sp)

    levels = lift_block_polys(12, 18, MOD_CHK2)
    B, P0, F = levels[18]
    s1 = (B * F[1]) % MOD_CHK2
    b2e2 = (B * B * F[2]) % MOD_CHK2
    defect = (s1 - b2e2) % MOD_CHK2
    check("B18_P0", P0 % MOD_Y == 101160853760679814964122247906394198679034)
    check("B18_S1_eq_b2e2", (s1 % MOD_Y) == (b2e2 % MOD_Y) == 659156132830267442430808152144808490023329)
    check("B18_defect_mod3p89", (defect % MOD_CHK) == 0)
    check("B18_defect_mod3p90", defect == 2 * (3 ** 89))

    status = "PASS" if failed == 0 else "FAIL"
    print(f"PASSED={passed} FAILED={failed} VERIFY_STATUS={status}")
    sys.exit(0 if failed == 0 else 1)

if __name__ == "__main__":
    main()
