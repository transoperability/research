#!/usr/bin/env python3
"""Read-only exact verifier for MOD278128389443693511257285776231761-DOCOSIC (3^68).

Pure Python standard library only (fractions, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI options:
  (none)         Run all exact checks (full verification including B = 3^14 & tower).
  --negative     Alias for --mutate 1 (must exit 1).
  --mutate N     Inject deliberate single mutation N in {1, 2, 3} (must exit 1):
                   1: perturb c_22 unit mod 3 (1 -> 2)
                   2: perturb Q_3(sigma)^22 term count check (45 -> 44)
                   3: perturb B = 3^14 quadratic discrepancy check (2 -> 1)
  --skip-b       Skip the B = 3^14 block and tower (fast prefix replay).
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 68          # 278,128,389,443,693,511,257,285,776,231,761
MOD_D = 3 ** 65          # 10,301,051,460,877,537,453,973,547,267,843
MOD_PREV = 3 ** 67       # 92,709,463,147,897,837,085,761,925,410,587
MOD_CHK = 3 ** 72        # 22,528,399,544,939,174,411,840,147,874,772,641
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 14              # 4,782,969 (PB_quad == PB_direct mod 3^70; breaks at 2*3^70 mod 3^72)
B_SUB = 3 ** 7           # 2,187 (exact sub-block polynomial degree 10 mod 3^72)
B_SUB_DEG = 10           # (B_SUB)^11 = 3^77 == 0 mod 3^72
N_SERIES = 120

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})", flush=True)


def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
    return c


def catalan(j):
    num = 1
    den = 1
    for i in range(1, j + 1):
        num *= (j + i)
        den *= i
    return num // (den * (j + 1))


def hensel_S_mod(N, mod, return_factors=False):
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
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]
    if return_factors:
        return S, (c3, c2, c1, c0, p0, r0, P, R, rho)
    return S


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


def build_sub_block_polys(b, deg, mod):
    """Exact polynomials for prod(x+j), sum 1/(x+j), and sum 1/(x+j)^2 over 1<=j<b, 3∤j."""
    poly = [0] * (deg + 1)
    poly[0] = 1
    s1_poly = [0] * (deg + 1)
    s2_poly = [0] * (deg + 1)
    for j in range(1, b):
        if j % 3 == 0:
            continue
        for d in range(deg, 0, -1):
            poly[d] = (poly[d] * j + poly[d - 1]) % mod
        poly[0] = (poly[0] * j) % mod
        ij = pow(j, -1, mod)
        p = ij
        for d in range(deg + 1):
            if d % 2 == 0:
                s1_poly[d] = (s1_poly[d] + p) % mod
            else:
                s1_poly[d] = (s1_poly[d] - p) % mod
            p = (p * ij) % mod
            if d % 2 == 0:
                s2_poly[d] = (s2_poly[d] + (d + 1) * p) % mod
            else:
                s2_poly[d] = (s2_poly[d] - (d + 1) * p) % mod
    return poly, s1_poly, s2_poly


def parse_args(argv):
    mutate = 0
    skip_b = False
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            mutate = 1
            i += 1
        elif arg == "--skip-b":
            skip_b = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                print("ERROR: --mutate requires 1, 2, or 3", file=sys.stderr)
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        elif arg.startswith("--mutate="):
            val = arg.split("=", 1)[1]
            if val not in ("1", "2", "3"):
                print("ERROR: --mutate requires 1, 2, or 3", file=sys.stderr)
                sys.exit(2)
            mutate = int(val)
            i += 1
        else:
            print(f"ERROR: unknown argument: {arg}", file=sys.stderr)
            sys.exit(2)
    if skip_b and mutate == 3:
        print("ERROR: --mutate 3 requires full mode (omit --skip-b)", file=sys.stderr)
        sys.exit(2)
    return mutate, skip_b


def main():
    mutate, skip_b = parse_args(sys.argv[1:])

    check("MOD_Y", MOD_Y, 278128389443693511257285776231761)
    check("MOD_D", MOD_D, 10301051460877537453973547267843)
    check("MOD_PREV", MOD_PREV, 92709463147897837085761925410587)
    check("MOD_CHK", MOD_CHK, 22528399544939174411840147874772641)

    S, (c3, c2, c1, c0, p0, r0, P, R, rho) = hensel_S_mod(N_SERIES, MOD_Y, return_factors=True)
    p0P = poly_mul(p0, P, N_SERIES, MOD_Y)
    p0R = poly_mul(p0, R, N_SERIES, MOD_Y)
    r0P = poly_mul(r0, P, N_SERIES, MOD_Y)
    r0R = poly_mul(r0, R, N_SERIES, MOD_Y)
    rho2 = poly_mul(rho, rho, N_SERIES, MOD_Y)
    check("quartic_c3", all((p0[k] - P[k]) % MOD_Y == c3[k] for k in range(N_SERIES + 1)), True)
    check("quartic_c2", all((R[k] + r0[k] - p0P[k]) % MOD_Y == c2[k] for k in range(N_SERIES + 1)), True)
    check("quartic_c1", all((p0R[k] - r0P[k]) % MOD_Y == c1[k] for k in range(N_SERIES + 1)), True)
    check("quartic_c0", all(r0R[k] == c0[k] for k in range(N_SERIES + 1)), True)
    check("rho_sq_eq_R", all(rho2[k] == R[k] for k in range(N_SERIES + 1)), True)
    check("v3_S68", v3(S[68]), 0)
    check("v3_S69", v3(S[69]), 0)

    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    expected_T = {
        63: 6104326791631133306058398380944,
        64: 199153661576965724110155247178298,
        65: 212888396858135774048786643535422,
        66: 20602102921755074907947094535686,
        67: 92709463147897837085761925410587,
        68: 185418926295795674171523850821174,
        69: 0,
        70: 0,
    }
    expected_q = {
        63: 113043088733909876038118488536,
        64: 3688030769943809705743615688487,
        65: 3942377719595106926829382287693,
        66: 381520424476945831628649898809,
        67: 6867367640585024969315698178562,
        68: 3433683820292512484657849089281,
        69: 0,
        70: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 26):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c21_mod_D", cm[21], 10046704511226240232887780668637)
    check("c22_mod_D", cm[22], 3433683820292512484657849089281)
    check("v3_C21", v3(catalan(21)), 1)
    check("v3_C22", v3(catalan(22)), 1)
    check("c22_v3", v3(cm[22]), 64)
    c22_u3_expected = 2 if mutate == 1 else 1
    check("c22_u3", (cm[22] // (3 ** 64)) % 3, c22_u3_expected)
    check("c23_mod_D", cm[23], 0)
    check("c24_mod_D", cm[24], 0)
    check("c25_mod_D", cm[25], 0)

    # Higher-precision c22 units (mod 9 and mod 27)
    f_c22 = Fraction((-1) ** 21 * (3 ** 63) * catalan(21), 2 ** 21)
    c22_mod_Y = (f_c22.numerator * pow(f_c22.denominator, -1, MOD_Y)) % MOD_Y
    check("c22_u9_mod_Y", (c22_mod_Y // (3 ** 64)) % 9, 7)
    check("c22_u27_mod_Y", (c22_mod_Y // (3 ** 64)) % 27, 16)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_hen = [0] * N_SERIES
    d_doc = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 23):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 21:
                d_hen[k] = (d_hen[k] + add) % MOD_D
            d_doc[k] = (d_doc[k] + add) % MOD_D

    mm_doc = [k for k in range(N_SERIES) if d_doc[k] != d_direct[k]]
    mm_hen = [k for k in range(N_SERIES) if d_hen[k] != d_direct[k]]
    check("docosic_mismatches", len(mm_doc), 0)
    check("hen_only_mismatches", len(mm_hen), 31)
    check("hen_only_first", mm_hen[0], 44)
    check("hen_only_last", mm_hen[-1], 107)
    check("mm_hen_split", (sum(k % 3 == 0 for k in mm_hen), sum(k % 3 == 1 for k in mm_hen), sum(k % 3 == 2 for k in mm_hen)), (18, 0, 13))

    print(f"[PARTIAL: series_and_mismatches] passed={PASSED} failed={FAILED}", flush=True)

    # Full mod-3 support of Q_3(sigma)^22 and algebraic (1+2*sigma) annihilation mechanism
    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_22 = poly_pow_dict(Q3, 22, 3)
    terms3 = sorted((k, v) for k, v in Q3_22.items() if k < N_SERIES)
    expected_Q3_22 = [
        (44, 1), (45, 2), (46, 2), (47, 2), (48, 1), (49, 1), (50, 2), (51, 1),
        (52, 1), (53, 1), (54, 2), (55, 2), (56, 2), (57, 1), (58, 1), (59, 2),
        (60, 1), (61, 1), (62, 2), (63, 1), (64, 1), (65, 1), (66, 2), (67, 2),
        (68, 1), (69, 2), (70, 2), (71, 2), (72, 1), (73, 1), (74, 1), (75, 2),
        (76, 2), (77, 1), (78, 2), (79, 2), (80, 1), (81, 2), (82, 2), (83, 2),
        (84, 1), (85, 1), (86, 2), (87, 1), (88, 1),
    ]
    check("Q3_22_terms", terms3, expected_Q3_22)
    q3_cnt_expected = 44 if mutate == 2 else 45
    check("Q3_22_count", len(terms3), q3_cnt_expected)
    check("Q3_22_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (15, 15, 15))

    lin_prod = poly_mul_dict(Q3_22, {0: 1, 1: 2}, 3)
    lin_split = (
        sum(k % 3 == 0 for k in lin_prod),
        sum(k % 3 == 1 for k in lin_prod),
        sum(k % 3 == 2 for k in lin_prod),
    )
    check("lin_1p2s_Q3_22_count", len(lin_prod), 24)
    check("lin_1p2s_Q3_22_split", lin_split, (15, 0, 9))

    g_m43 = pow_gamma_series(-43, 250, 3)
    g_quot = [0] * 251
    g_quot[0] = g_m43[0]
    for k in range(1, 251):
        g_quot[k] = (g_m43[k] - 2 * g_quot[k - 1]) % 3
    check("gamma_m43_div_1p2s_mod9", all(k % 9 == 0 for k, v in enumerate(g_quot) if v != 0), True)
    res_200 = poly_mul_dict(Q3_22, {k: v for k, v in enumerate(g_m43[:201]) if v != 0}, 3)
    check("res_k1_zero_to_200", all(k % 3 != 1 for k in res_200 if k <= 200), True)
    check("res_k125_val", res_200.get(125, 0), 2)

    print(f"[PARTIAL: q3_and_annihilation] passed={PASSED} failed={FAILED}", flush=True)

    if skip_b:
        print(f"passed={PASSED} failed={FAILED} SKIPPED_B=1", flush=True)
        sys.exit(0 if FAILED == 0 else 1)

    # Exact sub-block polynomial + harmonic sum evaluation for B = 3^14 mod 3^72
    sub_poly, s1_poly, s2_poly = build_sub_block_polys(B_SUB, B_SUB_DEG, MOD_CHK)
    chunks = B // B_SUB  # 2187
    P0 = 1
    S1 = 0
    S2 = 0
    for t in range(chunks):
        x = (t * B_SUB) % MOD_CHK
        vp = sub_poly[B_SUB_DEG]
        v1 = s1_poly[B_SUB_DEG]
        v2 = s2_poly[B_SUB_DEG]
        for d in range(B_SUB_DEG - 1, -1, -1):
            vp = (vp * x + sub_poly[d]) % MOD_CHK
            v1 = (v1 * x + s1_poly[d]) % MOD_CHK
            v2 = (v2 * x + s2_poly[d]) % MOD_CHK
        P0 = (P0 * vp) % MOD_CHK
        S1 = (S1 + v1) % MOD_CHK
        S2 = (S2 + v2) % MOD_CHK

    PB_direct = 1
    for t in range(chunks, 2 * chunks):
        x = (t * B_SUB) % MOD_CHK
        vp = sub_poly[B_SUB_DEG]
        for d in range(B_SUB_DEG - 1, -1, -1):
            vp = (vp * x + sub_poly[d]) % MOD_CHK
        PB_direct = (PB_direct * vp) % MOD_CHK

    e2 = ((S1 * S1 - S2) * pow(2, -1, MOD_CHK)) % MOD_CHK
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK

    check("B14_P0_mod_3p68", P0 % MOD_Y, 77283622468722871294768117796381)
    check("B14_BS1_mod_3p68", (B * S1) % MOD_Y, 144065797894724653147043292755670)
    check("B14_B2e2_mod_3p68", (B * B * e2) % MOD_Y, 144065797894724653147043292755670)
    check("B14_quad_balance_mod_3p72", (B * S1 - B * B * e2) % MOD_CHK, 11 * (3 ** 69))
    pb_diff_coeff = 1 if mutate == 3 else 2
    check("B14_PB_diff_mod_3p72", (PB_direct - PB_quad) % MOD_CHK, pb_diff_coeff * (3 ** 70))
    check("B14_PB_eq_mod_3p70", (PB_direct - PB_quad) % (3 ** 70), 0)

    print(f"[PARTIAL: b14_ceiling] passed={PASSED} failed={FAILED}", flush=True)

    def u3_fact_mod_shifted(n, mod):
        res = 1
        p0_m = P0 % mod
        bs1_m = (B * S1) % mod
        b2e2_m = (B * B * e2) % mod
        sp = [c % mod for c in sub_poly]
        while n > 0:
            qb, rem = divmod(n, B)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            if rem > 0:
                base = qb * B
                qs, rs = divmod(rem, B_SUB)
                for t in range(qs):
                    x = (base + t * B_SUB) % mod
                    val = sp[B_SUB_DEG]
                    for d in range(B_SUB_DEG - 1, -1, -1):
                        val = (val * x + sp[d]) % mod
                    res = (res * val) % mod
                tail_base = base + qs * B_SUB
                for j in range(1, rs + 1):
                    if j % 3 != 0:
                        res = (res * (tail_base + j)) % mod
            n //= 3
        return res

    def v3_fact(n):
        c = 0
        while n > 0:
            n //= 3
            c += n
        return c

    def comb_window_mod(lo, hi, mod_w):
        u_2lo = u3_fact_mod_shifted(2 * lo, mod_w)
        u_lo = u3_fact_mod_shifted(lo, mod_w)
        v_2lo = v3_fact(2 * lo)
        v_lo = v3_fact(lo)
        cw = {}
        for x in range(lo, hi + 1):
            if x > lo:
                for val in (2 * x - 1, 2 * x):
                    vv = v3(val)
                    v_2lo += vv
                    u_2lo = (u_2lo * (val // (3 ** vv))) % mod_w
                vv = v3(x)
                v_lo += vv
                u_lo = (u_lo * (x // (3 ** vv))) % mod_w
            vc = v_2lo - 2 * v_lo
            uc = (u_2lo * pow((u_lo * u_lo) % mod_w, -1, mod_w)) % mod_w
            cw[x] = (uc * pow(3, vc, mod_w)) % mod_w
        return cw

    q_polys = {}
    max_shift = 0
    for m in range(1, 23):
        vm = v3(cm[m])
        m_sub = MOD_D // (3 ** vm)
        qm = {k: q[k] % m_sub for k in range(2, N_SERIES) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qm, m, m_sub)
        qp = {k: v for k, v in qp.items() if k < N_SERIES and v != 0}
        q_polys[m] = (m_sub, qp)
        if qp:
            ms = max(qp.keys())
            if ms > max_shift:
                max_shift = ms

    def eval_yk_fast(k):
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 23):
            m_sub, qp = q_polys[m]
            r = m - 1
            den = 1
            for j in range(1, r + 1):
                den *= 2 * j - 1
            vden = v3(den)
            inv_den_u = pow(den // (3 ** vden), -1, m_sub)
            m_hi = m_sub * (3 ** vden)
            tm = 0
            for idx, coeff in qp.items():
                x = k - idx
                if x < 0:
                    continue
                c_hi = cw[x] % m_hi
                prod_num = 1
                for j in range(1, r + 1):
                    prod_num = (prod_num * (2 * x + 2 * j - 1)) % m_hi
                total = (c_hi * prod_num) % m_hi
                total = ((total // (3 ** vden)) * inv_den_u) % m_sub
                if x % 2 == 1:
                    total = (-total) % m_sub
                gx = (total * pow(8, -x, m_sub)) % m_sub
                tm = (tm + coeff * gx) % m_sub
            dk = (dk + cm[m] * tm) % MOD_D
        return (yk + 27 * dk) % MOD_Y

    for kt in (70, 85, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 116681905353775490458776302229342)
    check("y_367", eval_yk_fast(367), 103633115053524308658936219489633)
    check("y_368", eval_yk_fast(368), 160016986362425665185045094364775)

    expected_tower = {
        53: (257526286521938436349338681696075, 133913668991407986901656114481959),
        54: (61806308765265224723841283607058, 154515771913163061809603209017645),
        55: (92709463147897837085761925410587, 92709463147897837085761925410587),
        56: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}", flush=True)
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
