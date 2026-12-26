"""Read-only exact integer verifier for the second enneacosic level modulo 3^89."""
import math
import sys

MOD_Y = 3 ** 89
MOD_D = 3 ** 86
MOD_PREV = 3 ** 88
MOD_CHK = 3 ** 90
MOD_CHK2 = 3 ** 91
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

EXPECTED_T = {
    79: 1834734576317007685464394656824035163865924,
    80: 2796247434860596177293662170684359224015718,
    81: 2374548844541467258072876771965547675960065,
    82: 2885376158997446769053260346438808352469121,
    83: 525460388567999757388675812283692622971555,
    84: 1348903377235320896182575376343453973906726,
    85: 2095190156948353463005479504675483243494175,
    86: 215505273286116356194849320480906847902258,
    87: 0,
    88: 323257909929174534292273980721360271853387,
    89: 969773729787523602876821942164080815560161,
    90: 0,
}

EXPECTED_Q = {
    79: 33976566228092734916007308459704354886406,
    80: 51782359904825855135067817975636281926217,
    81: 97849445072297001235247085156625743011862,
    82: 107309210154815140327476410609834274058326,
    83: 63607066257973529000354474792146945734297,
    84: 24979692171024461040418062524878777294569,
    85: 92676136042794893919184172799402327595827,
    86: 3990838394187339929534246675572349035227,
    87: 0,
    88: 59862575912810098943013700133585235528405,
    89: 71835091095372118731616440160302282634086,
    90: 0,
}

EXPECTED_C = {
    26: (25729685120275031095762632887777833286100, 77, 4700),
    27: (88570335225729729382626305849225013773577, 78, 5393),
    28: (56758590495108834553375952719251186278784, 81, 128),
    29: (95780121460496158308821920213736376845448, 84, 8),
    30: (0, 999, 0),
    31: (0, 999, 0),
}

EXPECTED_Q29_MOD9 = [
    (58, 1), (59, 4), (60, 8), (61, 2), (62, 1), (63, 6),
    (67, 6), (68, 6), (69, 3), (70, 3), (71, 6),
    (85, 5), (86, 2), (87, 4), (88, 1), (89, 5), (90, 3),
    (103, 6), (104, 6), (105, 3), (106, 3), (107, 6),
    (112, 8), (113, 5), (114, 1), (115, 7), (116, 8), (117, 3),
]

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
    d = (92 // r_start) + 1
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
    mutate = None
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mutate = sys.argv[2]

    passed = 0
    failed = 0

    def check(name, cond):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name}")

    check("MOD_Y_exact", MOD_Y == 2909321189362570808630465826492242446680483)
    check("MOD_D_exact", MOD_D == 107752636643058178097424660240453423951129)
    check("MOD_PREV_exact", MOD_PREV == 969773729787523602876821942164080815560161)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    if mutate == "1":
        q[89] = (q[89] + 1) % MOD_D

    for k, val in EXPECTED_T.items():
        check(f"T_{k}", T[k] == val)
    for k, val in EXPECTED_Q.items():
        check(f"q_{k}", q[k] == val)
    check("T_89_eq_3p88", T[89] == 3 ** 88)

    c = {}
    for m in range(1, 35):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    for m, (exp_val, exp_v, exp_u) in EXPECTED_C.items():
        v = v3(c[m])
        unit_mod = 3 ** (86 - v) if v < 86 else 1
        u = (c[m] // (3 ** v)) % unit_mod if v < 86 else 0
        check(f"c_{m}_val", c[m] == exp_val)
        check(f"c_{m}_v3", v == exp_v)
        check(f"c_{m}_u", u == exp_u)

    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    Q29_9 = poly_pow_dict(Q_dict, 29, 9)
    if mutate == "2":
        Q29_9[64] = 1
    s29 = sorted(Q29_9.items())
    sp29 = tuple(sum(1 for k, _ in s29 if k % 3 == r) for r in (0, 1, 2))
    vc29 = tuple(sum(1 for _, v in s29 if v3(v) == e) for e in range(2))
    v3_1_29 = sorted(k for k, v in s29 if v3(v) == 1)
    gaps29 = sorted(k for k in range(58, 118) if k not in Q29_9)
    check("Q29_count", len(s29) == 28)
    check("Q29_span", (s29[0][0], s29[-1][0]) == (58, 117))
    check("Q29_split", sp29 == (8, 10, 10))
    check("Q29_v3_counts", vc29 == (15, 13))
    check("Q29_v3_1_entries", v3_1_29 == [63, 67, 68, 69, 70, 71, 90, 103, 104, 105, 106, 107, 117])
    check("Q29_gaps_len", len(gaps29) == 32)
    check("Q29_entries_mod9", s29 == EXPECTED_Q29_MOD9)

    Q28_243 = poly_pow_dict(Q_dict, 28, 243)
    s28 = sorted(Q28_243.items())
    sp28 = tuple(sum(1 for k, _ in s28 if k % 3 == r) for r in (0, 1, 2))
    vc28 = tuple(sum(1 for _, v in s28 if v3(v) == e) for e in range(5))
    v3_4_28 = sorted(k for k, v in s28 if v3(v) == 4)
    gaps28 = sorted(k for k in range(56, 117) if k not in Q28_243)
    check("Q28_count", len(s28) == 61)
    check("Q28_span", (s28[0][0], s28[-1][0]) == (56, 116))
    check("Q28_split", sp28 == (20, 20, 21))
    check("Q28_v3_counts", vc28 == (9, 9, 34, 5, 4))
    check("Q28_v3_4_entries", v3_4_28 == [62, 68, 115, 116])
    check("Q28_k62_val", Q28_243.get(62, 0) == 162)
    check("Q28_k68_val", Q28_243.get(68, 0) == 81)
    check("Q28_gaps_empty", gaps28 == [])

    Q27_6561 = poly_pow_dict(Q_dict, 27, 6561)
    s27 = sorted(Q27_6561.items())
    sp27 = tuple(sum(1 for k, _ in s27 if k % 3 == r) for r in (0, 1, 2))
    vc27 = tuple(sum(1 for _, v in s27 if v3(v) == e) for e in range(8))
    gaps27 = sorted(k for k in range(54, 112) if k not in Q27_6561)
    check("Q27_count", len(s27) == 58)
    check("Q27_span", (s27[0][0], s27[-1][0]) == (54, 111))
    check("Q27_split", sp27 == (20, 19, 19))
    check("Q27_v3_counts", vc27 == (3, 2, 12, 26, 10, 4, 1, 0))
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
        ("omit29", 28, 56, (58, 119), (18, 21, 17)),
        ("omit28", 27, 63, (56, 119), (21, 20, 22)),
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
    if mutate == "3":
        defect = (defect + 3 ** 89) % MOD_CHK2
    check("B18_P0", P0 % MOD_Y == 2040708313335727020717766132234555829799356)
    check("B18_S1_eq_b2e2", (s1 % MOD_Y) == (b2e2 % MOD_Y) == 1628929862617791045307630094308889305583490)
    check("B18_defect_mod3p89", (defect % MOD_Y) == 0)
    check("B18_defect_mod3p90", (defect % MOD_CHK) == 2 * (3 ** 89))

    status = "PASS" if failed == 0 else "FAIL"
    print(f"PASSED={passed} FAILED={failed} VERIFY_STATUS={status}")
    sys.exit(0 if failed == 0 else 1)

if __name__ == "__main__":
    main()
