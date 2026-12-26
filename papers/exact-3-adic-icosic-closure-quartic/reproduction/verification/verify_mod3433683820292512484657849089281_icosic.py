#!/usr/bin/env python3
"""Read-only exact verifier for MOD3433683820292512484657849089281-ICOSIC (3^64).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI options:
  (none)         Run all exact checks (full verification including B = 3^13 & tower).
  --negative     Alias for --mutate 1 (must exit 1).
  --mutate N     Inject deliberate single mutation N in {1, 2, 3} (must exit 1):
                   1: perturb c_20 unit mod 27 (26 -> 25)
                   2: perturb Q_27(sigma)^20 term count check (42 -> 41)
                   3: perturb B = 3^13 quadratic discrepancy check (2 -> 1)
  --skip-b       Skip the B = 3^13 direct loop and tower (fast 64-check prefix replay).
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 64          # 3,433,683,820,292,512,484,657,849,089,281
MOD_D = 3 ** 61          # 127,173,474,825,648,610,542,883,299,603
MOD_PREV = 3 ** 63       # 1,144,561,273,430,837,494,885,949,696,427
MOD_CHK = 3 ** 67        # 92,709,463,147,897,837,085,761,925,410,587
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 13              # 1,594,323 (exact mod 3^65; PB_quad breaks at 2*3^65 mod 3^67)
B_SUB = 3 ** 7           # 2,187 (exact sub-block polynomial degree 9 mod 3^67)
B_SUB_DEG = 9            # (B_SUB)^10 = 3^70 == 0 mod 3^67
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
    return math.comb(2 * j, j) // (j + 1)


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


def build_sub_block_poly(b, deg, mod):
    """Exact polynomial coeffs [e_0, ..., e_deg] of prod_{1<=j<b, 3∤j} (x + j) mod `mod`."""
    poly = [0] * (deg + 1)
    poly[0] = 1
    for j in range(1, b):
        if j % 3 == 0:
            continue
        for d in range(deg, 0, -1):
            poly[d] = (poly[d] * j + poly[d - 1]) % mod
        poly[0] = (poly[0] * j) % mod
    return poly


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

    check("MOD_Y", MOD_Y, 3433683820292512484657849089281)
    check("MOD_D", MOD_D, 127173474825648610542883299603)
    check("MOD_PREV", MOD_PREV, 1144561273430837494885949696427)
    check("MOD_CHK", MOD_CHK, 92709463147897837085761925410587)

    S, (c3, c2, c1, c0, p0, r0, P, R, rho) = hensel_S_mod(N_SERIES, MOD_Y, return_factors=True)
    # Explicit quartic factorization and square-root checks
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
    check("v3_S64", v3(S[64]), 1)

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
        57: 280514331302665247946442175256,
        58: 554225143375974808909108700739,
        59: 1149271402128083739720871300116,
        60: 918475095963017742809712719355,
        61: 169564633100864814057177732804,
        62: 635867374128243052714416498015,
        63: 2670642971338620821400549291663,
        64: 0,
        65: 0,
        66: 0,
    }
    expected_q = {
        57: 5194709838938245332341521764,
        58: 73850165993860875806795514630,
        59: 21282803743112661846682801854,
        60: 80595535486213522730880774234,
        61: 3140085798164163223281069126,
        62: 75362059155939917358745659024,
        63: 113043088733909876038118488536,
        64: 0,
        65: 0,
        66: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 24):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c18_mod_D", cm[18], 119336182494016655831278491270)
    check("c19_mod_D", cm[19], 108681858458681871561339225861)
    check("c20_mod_D", cm[20], 122463346128402365707961695914)
    check("v3_C19", v3(catalan(19)), 1)
    check("v3_C20", v3(catalan(20)), 1)
    check("c20_v3", v3(cm[20]), 58)
    check("c20_u3", (cm[20] // (3 ** 58)) % 3, 2)
    check("c20_u9", (cm[20] // (3 ** 58)) % 9, 8)
    c20_u27_expected = 25 if mutate == 1 else 26
    check("c20_u27", (cm[20] // (3 ** 58)) % 27, c20_u27_expected)
    check("c21_mod_D", cm[21], 0)
    check("c22_mod_D", cm[22], 0)
    check("c23_mod_D", cm[23], 0)

    # Check c21 mod 3^64 directly (resolving Open Question 1)
    f_c21 = Fraction((-1) ** 20 * (3 ** 60) * catalan(20), 2 ** 20)
    c21_mod_Y = (f_c21.numerator * pow(f_c21.denominator, -1, MOD_Y)) % MOD_Y
    check("c21_v3_mod_Y", v3(c21_mod_Y), 61)
    check("c21_u27_mod_Y", (c21_mod_Y // (3 ** 61)) % 27, 25)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_non = [0] * N_SERIES
    d_ico = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 21):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 19:
                d_non[k] = (d_non[k] + add) % MOD_D
            d_ico[k] = (d_ico[k] + add) % MOD_D

    mm_ico = [k for k in range(N_SERIES) if d_ico[k] != d_direct[k]]
    mm_non = [k for k in range(N_SERIES) if d_non[k] != d_direct[k]]
    check("icosic_mismatches", len(mm_ico), 0)
    check("nonadecic_only_mismatches", len(mm_non), 77)
    check("nonadecic_only_first", mm_non[0], 40)
    check("nonadecic_only_last", mm_non[-1], 119)
    check("mm_non_split", (sum(k % 3 == 0 for k in mm_non), sum(k % 3 == 1 for k in mm_non), sum(k % 3 == 2 for k in mm_non)), (24, 26, 27))
    sub58 = [k for k in mm_non if v3((d_direct[k] - d_non[k]) % MOD_D) == 58]
    sub59 = [k for k in mm_non if v3((d_direct[k] - d_non[k]) % MOD_D) == 59]
    sub60 = [k for k in mm_non if v3((d_direct[k] - d_non[k]) % MOD_D) == 60]
    check("mm_non_v58", (len(sub58), (sum(k % 3 == 0 for k in sub58), sum(k % 3 == 1 for k in sub58), sum(k % 3 == 2 for k in sub58))), (42, (12, 18, 12)))
    check("mm_non_v59", (len(sub59), (sum(k % 3 == 0 for k in sub59), sum(k % 3 == 1 for k in sub59), sum(k % 3 == 2 for k in sub59))), (23, (11, 5, 7)))
    check("mm_non_v60", (len(sub60), (sum(k % 3 == 0 for k in sub60), sum(k % 3 == 1 for k in sub60), sum(k % 3 == 2 for k in sub60))), (12, (1, 3, 8)))

    print(f"[PARTIAL: series_and_tiers] passed={PASSED} failed={FAILED}", flush=True)

    # Mod-27 support of Q_27(sigma)^20
    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_terms", sorted(Q27.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_20 = poly_pow_dict(Q27, 20, 27)
    terms27 = sorted((k, v) for k, v in Q27_20.items() if k < N_SERIES)
    expected_Q27_20 = [
        (40, 19), (41, 4), (42, 26), (43, 5), (44, 22), (45, 12), (46, 6), (47, 21),
        (49, 1), (50, 22), (51, 26), (52, 8), (53, 7), (54, 9), (55, 15), (56, 9),
        (57, 15), (58, 20), (59, 5), (60, 22), (61, 25), (62, 11), (63, 15), (64, 9),
        (65, 3), (66, 3), (67, 20), (68, 2), (69, 10), (70, 16), (71, 8), (72, 21),
        (73, 24), (74, 6), (75, 3), (76, 13), (77, 1), (78, 8), (79, 2), (80, 10),
        (81, 15), (82, 9),
    ]
    check("Q27_20_terms", terms27, expected_Q27_20)
    q27_cnt_expected = 41 if mutate == 2 else 42
    check("Q27_20_count", len(terms27), q27_cnt_expected)
    zeros27 = [k for k in range(40, terms27[-1][0] + 1) if k not in Q27_20]
    check("Q27_20_zeros", zeros27, [48])
    check("Q27_20_split", (sum(k % 3 == 0 for k, _ in terms27), sum(k % 3 == 1 for k, _ in terms27), sum(k % 3 == 2 for k, _ in terms27)), (13, 15, 14))
    u0_terms = [(k, v) for k, v in terms27 if v % 3 != 0]
    u1_terms = [(k, v) for k, v in terms27 if v % 3 == 0 and v % 9 != 0]
    u2_terms = [(k, v) for k, v in terms27 if v % 9 == 0]
    check("Q27_20_unit_split", (len(u0_terms), (sum(k % 3 == 0 for k, _ in u0_terms), sum(k % 3 == 1 for k, _ in u0_terms), sum(k % 3 == 2 for k, _ in u0_terms))), (25, (5, 10, 10)))
    check("Q27_20_v1_split", (len(u1_terms), (sum(k % 3 == 0 for k, _ in u1_terms), sum(k % 3 == 1 for k, _ in u1_terms), sum(k % 3 == 2 for k, _ in u1_terms))), (13, (7, 3, 3)))
    check("Q27_20_v2_split", (len(u2_terms), (sum(k % 3 == 0 for k, _ in u2_terms), sum(k % 3 == 1 for k, _ in u2_terms), sum(k % 3 == 2 for k, _ in u2_terms))), (4, (1, 2, 1)))

    print(f"[PARTIAL: q27_support] passed={PASSED} failed={FAILED}", flush=True)

    if skip_b:
        print(f"passed={PASSED} failed={FAILED} SKIPPED_B=1", flush=True)
        sys.exit(0 if FAILED == 0 else 1)

    # Block size B = 3^13 stability & exact quadratic ceiling mod 3^67
    P0 = 1
    S1 = 0
    S2 = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % MOD_CHK
        ij = pow(j, -1, MOD_CHK)
        S1 = (S1 + ij) % MOD_CHK
        S2 = (S2 + ij * ij) % MOD_CHK
    e2 = ((S1 * S1 - S2) * pow(2, -1, MOD_CHK)) % MOD_CHK
    PB_direct = 1
    for j in range(B + 1, 2 * B):
        if j % 3 == 0:
            continue
        PB_direct = (PB_direct * j) % MOD_CHK
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK

    check("B13_P0_mod_3p64", P0 % MOD_Y, 769437944195434741533352192181)
    check("B13_BS1_mod_3p64", (B * S1) % MOD_Y, 1902086472104696891158569160929)
    check("B13_B2e2_mod_3p64", (B * B * e2) % MOD_Y, 1902086472104696891158569160929)
    check("B13_quad_balance_mod_3p67", (B * S1 - B * B * e2) % MOD_CHK, 11 * (3 ** 64))
    pb_diff_coeff = 1 if mutate == 3 else 2
    check("B13_PB_diff_mod_3p67", (PB_direct - PB_quad) % MOD_CHK, pb_diff_coeff * (3 ** 65))
    check("B13_PB_eq_mod_3p65", (PB_direct - PB_quad) % (3 ** 65), 0)

    print(f"[PARTIAL: b13_ceiling] passed={PASSED} failed={FAILED}", flush=True)

    # Exact sub-block polynomial for fast remainder evaluation mod 3^67
    # Since (B_SUB)^10 = 3^70 == 0 mod 3^67, degree-9 expansion is exact.
    sub_poly = build_sub_block_poly(B_SUB, B_SUB_DEG, MOD_CHK)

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
    for m in range(1, 21):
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
        for m in range(1, 21):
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

    check("y_366", eval_yk_fast(366), 3370339284122578465067282283069)
    check("y_367", eval_yk_fast(367), 622600444748934119200746811203)
    check("y_368", eval_yk_fast(368), 2067530628970090890784036257849)

    expected_tower = {
        49: (3179336870641215263572082490075, 1653255172733431937057482894839),
        50: (763040848953891663257299797618, 1907602122384729158143249494045),
        51: (1144561273430837494885949696427, 1144561273430837494885949696427),
        52: (0, 0),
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
