"""Read-only exact integer verifier for the third enneacosic level modulo 3^90 (B_19 promotion)."""
import math
import sys

MOD_Y = 3 ** 90
MOD_D = 3 ** 87
MOD_PREV = 3 ** 89
MOD_CHK = 3 ** 94
MOD_CHK2 = 3 ** 95
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

EXPECTED_T = {
    80: 2796247434860596177293662170684359224015718,
    81: 2374548844541467258072876771965547675960065,
    82: 8704018537722588386314191999423293245830087,
    83: 525460388567999757388675812283692622971555,
    84: 4258224566597891704813041202835696420587209,
    85: 2095190156948353463005479504675483243494175,
    86: 3124826462648687164825315146973149294582741,
    87: 5818642378725141617260931652984484893360966,
    88: 323257909929174534292273980721360271853387,
    89: 6788416108512665220137753595148565708921127,
    90: 0,
    91: 0,
}

EXPECTED_Q = {
    80: 51782359904825855135067817975636281926217,
    81: 205602081715355179332671745397079166962991,
    82: 322814483440931496522325731090741121960584,
    83: 171359702901031707097779135032600369685426,
    84: 240484965457140817235267383005785625196827,
    85: 200428772685853072016608833039855751546956,
    86: 219496111680303696124383567156479196937485,
    87: 107752636643058178097424660240453423951129,
    88: 167615212555868277040438360374038659479534,
    89: 287340364381488474926465760641209130536344,
    90: 0,
    91: 0,
}

# Sentinel 999 denotes valuation >= 87 (i.e., zero modulo MOD_D = 3^87), not v_3 = 999.
EXPECTED_C = {
    26: (25729685120275031095762632887777833286100, 77, 4700),
    27: (304075608511846085577475626330131861675835, 78, 18515),
    28: (56758590495108834553375952719251186278784, 81, 128),
    29: (203532758103554336406246580454189800796577, 84, 17),
    30: (0, 999, 0),
    31: (0, 999, 0),
    32: (0, 999, 0),
}

EXPECTED_Q30_3 = {
    60: 1,
    63: 2,
    66: 2,
    87: 2,
    90: 1,
    93: 1,
    114: 2,
    117: 1,
}

def v3(x):
    if x == 0:
        return 999  # Sentinel for zero modulo the working modulus.
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c

def catalan(n):
    return math.comb(2 * n, n) // (n + 1)

def hensel_quartic_mod(N, mod):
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
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]
    return S, (c3, c2, c1, c0), (P, R, p0, r0, rho)

def sqrt_series_mod(A, N, mod):
    """Compute y(sigma) = sqrt(A(sigma)) mod (mod, sigma^(N+1)) with A[0] = 1, y[0] = 1."""
    inv2 = pow(2, -1, mod)
    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % mod
        y[k] = ((A[k] - conv) * inv2) % mod
    return y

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
    d = (96 // r_start) + 1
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
    skip_b = False
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--mutate" and i + 1 < len(args) and args[i + 1] in ("1", "2", "3"):
            mutate = args[i + 1]
            i += 2
        elif args[i] == "--skip-b":
            skip_b = True
            i += 1
        else:
            print(f"ERROR: unknown or invalid argument: {args[i]}", file=sys.stderr)
            sys.exit(2)

    passed = 0
    failed = 0

    def check(name, cond):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name}")

    check("MOD_Y_exact", MOD_Y == 8727963568087712425891397479476727340041449)
    check("MOD_D_exact", MOD_D == 323257909929174534292273980721360271853387)
    check("MOD_PREV_exact", MOD_PREV == 2909321189362570808630465826492242446680483)

    S, (c3, c2, c1, c0), (P, R, p0, r0, rho) = hensel_quartic_mod(N_SERIES, MOD_Y)

    # Verify quartic factorization (t^2 - P t + R)(t^2 + p0 t + r0) = t^4 + c3 t^3 + c2 t^2 + c1 t + c0
    check("sys_p0_minus_P_eq_c3", all((p0[k] - P[k] - c3[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)))
    p0P = poly_mul(p0, P, N_SERIES, MOD_Y)
    check("sys_R_plus_r0_minus_p0P_eq_c2", all((R[k] + r0[k] - p0P[k] - c2[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)))
    p0R = poly_mul(p0, R, N_SERIES, MOD_Y)
    r0P = poly_mul(r0, P, N_SERIES, MOD_Y)
    check("sys_p0R_minus_r0P_eq_c1", all((p0R[k] - r0P[k] - c1[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)))
    r0R = poly_mul(r0, R, N_SERIES, MOD_Y)
    check("sys_r0R_eq_c0", all((r0R[k] - c0[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)))
    rho2 = poly_mul(rho, rho, N_SERIES, MOD_Y)
    check("sys_rho_sq_eq_R", all((rho2[k] - R[k]) % MOD_Y == 0 for k in range(N_SERIES + 1)))
    check("sys_4S_eq_P_plus_2rho", all((4 * S[k] - (P[k] + 2 * rho[k])) % MOD_Y == 0 for k in range(N_SERIES + 1)))

    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D

    check("T_div27_all_k", all(T[k] % 27 == 0 for k in range(N_SERIES)))
    check("54q_eq_T_all_k", all((54 * q[k] - T[k]) % MOD_Y == 0 for k in range(N_SERIES)))

    # Independent Hensel square-root branch y(sigma) = (1 + sigma/2 + T(sigma))^(1/2)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        A[k] = T[k]
    y_branch = sqrt_series_mod(A, N_SERIES, MOD_Y)
    y2 = poly_mul(y_branch, y_branch, N_SERIES, MOD_Y)
    check("y_sq_eq_A_all_k", all((y2[k] - A[k]) % MOD_Y == 0 for k in range(N_SERIES)))

    gamma_branch = pow_gamma_series(1, N_SERIES, MOD_Y)
    g_A = [0] * (N_SERIES + 1); g_A[0] = 1; g_A[1] = INV2
    g2 = poly_mul(gamma_branch, gamma_branch, N_SERIES, MOD_Y)
    check("gamma_sq_eq_1_plus_sigma_over_2", all((g2[k] - g_A[k]) % MOD_Y == 0 for k in range(N_SERIES)))
    check("yg_div27_all_k", all((y_branch[k] - gamma_branch[k]) % 27 == 0 for k in range(N_SERIES)))

    d_exact = [(((y_branch[k] - gamma_branch[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    if mutate == "1":
        q[87] = (q[87] + 1) % MOD_D

    for k, val in EXPECTED_T.items():
        check(f"T_{k}", T[k] == val)
    for k, val in EXPECTED_Q.items():
        check(f"q_{k}", q[k] == val)
    check("q_87_eq_3p86", q[87] == 3 ** 86)

    c = {}
    for m in range(1, 35):
        val = ((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * catalan(m - 1)
        c[m] = (val * pow(2 ** (m - 1), -1, MOD_D)) % MOD_D

    for m, (exp_val, exp_v, exp_u) in EXPECTED_C.items():
        v = v3(c[m])
        unit_mod = 3 ** (87 - v) if v < 87 else 1
        u = (c[m] // (3 ** v)) % unit_mod if v < 87 else 0
        check(f"c_{m}_val", c[m] == exp_val)
        check(f"c_{m}_v3", v == exp_v)
        check(f"c_{m}_u", u == exp_u)

    # Check exact v_3(c_30) = 87 (so c_30 vanishes mod 3^87)
    c30_raw_v3 = v3(3 ** 87 * catalan(29))
    check("c_30_raw_v3_eq_87", c30_raw_v3 == 87)

    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    Q30_3 = poly_pow_dict(Q_dict, 30, 3)
    s30 = sorted(Q30_3.items())
    check("Q30_count", len(s30) == 8)
    check("Q30_span", (s30[0][0], s30[-1][0]) == (60, 117))
    check("Q30_split", tuple(sum(1 for k, _ in s30 if k % 3 == r) for r in (0, 1, 2)) == (8, 0, 0))
    check("Q30_exact_dict", Q30_3 == EXPECTED_Q30_3)

    # Prior-height Q_9^29 mod 9
    Q29_9 = poly_pow_dict(Q_dict, 29, 9)
    s29_9 = sorted(Q29_9.items())
    gaps29_9 = sorted(k for k in range(58, 118) if k not in Q29_9)
    check("Q29_mod9_count", len(s29_9) == 28)
    check("Q29_mod9_span", (s29_9[0][0], s29_9[-1][0]) == (58, 117))
    check("Q29_mod9_gaps_count", len(gaps29_9) == 32)

    Q29_27 = poly_pow_dict(Q_dict, 29, 27)
    if mutate == "2":
        Q29_27[66] = 9
    s29 = sorted(Q29_27.items())
    sp29 = tuple(sum(1 for k, _ in s29 if k % 3 == r) for r in (0, 1, 2))
    vc29 = tuple(sum(1 for _, v in s29 if v3(v) == e) for e in range(3))
    v3_2_29 = sorted(k for k, v in s29 if v3(v) == 2)
    gaps29 = sorted(k for k in range(58, 119) if k not in Q29_27)
    check("Q29_count", len(s29) == 53)
    check("Q29_span", (s29[0][0], s29[-1][0]) == (58, 118))
    check("Q29_split", sp29 == (19, 18, 16))
    check("Q29_v3_counts", vc29 == (15, 13, 25))
    check("Q29_v3_2_entries", v3_2_29 == [64, 65, 72, 74, 75, 77, 78, 79, 81, 82, 84, 91, 92, 93, 95, 96, 97, 99, 100, 102, 108, 109, 110, 111, 118])
    check("Q29_gaps", gaps29 == [66, 73, 76, 80, 83, 94, 98, 101])

    # Prior-height Q_243^28 mod 243
    Q28_243 = poly_pow_dict(Q_dict, 28, 243)
    s28_243 = sorted(Q28_243.items())
    check("Q28_mod243_count", len(s28_243) == 61)
    check("Q28_mod243_span", (s28_243[0][0], s28_243[-1][0]) == (56, 116))

    Q28_729 = poly_pow_dict(Q_dict, 28, 729)
    s28 = sorted(Q28_729.items())
    sp28 = tuple(sum(1 for k, _ in s28 if k % 3 == r) for r in (0, 1, 2))
    vc28 = tuple(sum(1 for _, v in s28 if v3(v) == e) for e in range(6))
    gaps28 = sorted(k for k in range(56, 117) if k not in Q28_729)
    check("Q28_count", len(s28) == 61)
    check("Q28_span", (s28[0][0], s28[-1][0]) == (56, 116))
    check("Q28_split", sp28 == (20, 20, 21))
    check("Q28_v3_counts", vc28 == (9, 9, 34, 5, 4, 0))
    check("Q28_gaps_empty", gaps28 == [])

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

    # Compare every truncation directly against independent d_exact = ((y - gamma) mod 3^90) / 27
    for label, m_max, exp_cnt, exp_span, exp_sp, exp_v3_dist in [
        ("omit30", 29, 0, None, None, None),
        ("omit29", 28, 58, (58, 119), (19, 21, 18), {84: 35, 85: 21, 86: 2}),
        ("omit28", 27, 63, (56, 119), (21, 20, 22), {81: 21, 82: 23, 83: 10, 84: 7, 85: 2}),
        ("omit27_28", 26, 66, (54, 119), (22, 22, 22), {78: 33, 79: 21, 80: 9, 81: 2, 82: 1}),
    ]:
        d_sub = build_d(m_max)
        diff = [(d_exact[k] - d_sub[k]) % MOD_D for k in range(N_SERIES)]
        nz = [k for k, v in enumerate(diff) if v != 0]
        check(f"trunc_{label}_cnt", len(nz) == exp_cnt)
        if exp_cnt > 0:
            check(f"trunc_{label}_span", (min(nz), max(nz)) == exp_span)
            check(f"trunc_{label}_split", tuple(sum(1 for k in nz if k % 3 == r) for r in (0, 1, 2)) == exp_sp)
            vdist = {}
            for k in nz:
                vk = v3(diff[k])
                vdist[vk] = vdist.get(vk, 0) + 1
            check(f"trunc_{label}_v3_dist", vdist == exp_v3_dist)

    if not skip_b:
        levels = lift_block_polys(12, 19, MOD_CHK2)
        B18, P0_18, F18 = levels[18]
        s1_18 = (B18 * F18[1]) % MOD_Y
        b2e2_18 = (B18 * B18 * F18[2]) % MOD_Y
        defect_18 = (s1_18 - b2e2_18) % MOD_Y
        check("B18_defect_mod3p89", (defect_18 % MOD_PREV) == 0)
        check("B18_defect_mod3p90", defect_18 == 2 * (3 ** 89))

        B, P0, F = levels[19]
        s1 = (B * F[1]) % MOD_CHK2
        b2e2 = (B * B * F[2]) % MOD_CHK2
        defect = (s1 - b2e2) % MOD_CHK2
        if mutate == "3":
            defect = (defect + 3 ** 93) % MOD_CHK2
        check("B19_P0", P0 % MOD_Y == 2340590069659808071862205711782198408964620)
        check("B19_S1_eq_b2e2", (s1 % MOD_Y) == (b2e2 % MOD_Y) == 341288450241796093849025148956374550546985)
        check("B19_defect_mod3p94", (defect % MOD_CHK) == 0)
        check("B19_defect_mod3p95", defect == 2 * (3 ** 94))
        print(f"PASSED={passed} FAILED={failed} VERIFY_STATUS={'PASS' if failed == 0 else 'FAIL'}")
    else:
        print(f"SKIP_B PASSED={passed} FAILED={failed} VERIFY_STATUS={'PASS' if failed == 0 else 'FAIL'}")

    sys.exit(0 if failed == 0 else 1)

if __name__ == "__main__":
    main()
