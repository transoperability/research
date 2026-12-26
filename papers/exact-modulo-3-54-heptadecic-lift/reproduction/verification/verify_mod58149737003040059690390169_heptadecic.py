#!/usr/bin/env python3
"""Read-only exact verifier for MOD58149737003040059690390169-HEPTADECIC (3^54).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI options:
  (none)          Run full verification suite (exit 0 if all pass, 1 otherwise).
  --mutate N      Inject single-mutation negative control N in {1, 2, 3}:
                    1: perturb c17_u3 expectation (2 instead of 1)
                    2: perturb hexadecic_only_mismatches expectation (44 instead of 45)
                    3: perturb B12_BS1_minus_B2e2_mod_3p56 expectation (1 instead of 0)
  --negative [N]  Alias for --mutate N (default N=1 when omitted).
  Any other flag  Print usage error to stderr and exit 2.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 54          # 58,149,737,003,040,059,690,390,169
MOD_D = 3 ** 51          # 2,153,693,963,075,557,766,310,747
MOD_PREV = 3 ** 53       # 19,383,245,667,680,019,896,796,723
MOD_CHK = 3 ** 56        # 523,347,633,027,360,537,213,511,521
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 12
N_SERIES = 120

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})")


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
    P[0] = 20 % mod
    R = [0] * (N + 1)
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
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)], (c0, c1, c2, c3, p0, r0, P, R, rho)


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


def parse_args(argv):
    if not argv:
        return None
    if len(argv) == 1 and argv[0] == "--negative":
        return 1
    if len(argv) == 2 and argv[0] in ("--mutate", "--negative") and argv[1] in ("1", "2", "3"):
        return int(argv[1])
    sys.stderr.write("Usage: verify_mod58149737003040059690390169_heptadecic.py [--mutate {1,2,3} | --negative [{1,2,3}]]\n")
    sys.exit(2)


def main(argv=None):
    mutate = parse_args(sys.argv[1:] if argv is None else argv)

    check("MOD_Y", MOD_Y, 58149737003040059690390169)
    check("MOD_D", MOD_D, 2153693963075557766310747)
    check("MOD_PREV", MOD_PREV, 19383245667680019896796723)
    check("MOD_CHK", MOD_CHK, 523347633027360537213511521)

    S, (c0, c1, c2, c3, p0, r0, P, R, rho) = hensel_S_mod(N_SERIES, MOD_Y)
    # Exact quartic factorization gate: (X^2 - P X + R)(X^2 + p0 X + r0) = X^4 + c3 X^3 + c2 X^2 + c1 X + c0
    f_c3 = [(p0[k] - P[k]) % MOD_Y for k in range(N_SERIES + 1)]
    f_c2 = [(R[k] + r0[k] - poly_mul(p0, P, N_SERIES, MOD_Y)[k]) % MOD_Y for k in range(N_SERIES + 1)]
    f_c1 = [(poly_mul(p0, R, N_SERIES, MOD_Y)[k] - poly_mul(r0, P, N_SERIES, MOD_Y)[k]) % MOD_Y for k in range(N_SERIES + 1)]
    f_c0 = poly_mul(r0, R, N_SERIES, MOD_Y)
    check("quartic_factorization_mod_3p54", (f_c3 == c3 and f_c2 == c2 and f_c1 == c1 and f_c0 == c0), True)
    check("rho_sq_eq_R_mod_3p54", poly_mul(rho, rho, N_SERIES, MOD_Y) == R, True)

    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    t_rem_bad = 0
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        if T[k] % 27 != 0:
            t_rem_bad += 1
        q[k] = ((T[k] // 27) * INV2) % MOD_D
    check("T_div_27_exact", t_rem_bad, 0)

    expected_T = {
        51: 14357959753837051775404980,
        52: 6461081889226673298932241,
        53: 25844327556906693195728964,
        54: 19383245667680019896796723,
        55: 0,
        56: 0,
    }
    expected_q = {
        51: 265888143589575032877870,
        52: 1196496646153087647950415,
        53: 478598658461235059180166,
        54: 1435795975383705177540498,
        55: 0,
        56: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 21):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C16", v3(catalan(16)), 2)
    check("v3_C17", v3(catalan(17)), 1)
    check("v3_C18", v3(catalan(18)), 1)
    check("v3_C19", v3(catalan(19)), 1)
    check("c14_mod_D", cm[14], 1695876807439004017427757)
    check("c15_mod_D", cm[15], 712974133180934532605844)
    check("c16_mod_D", cm[16], 106355257435830013151148)
    check("c17_mod_D", cm[17], 717897987691852588770249)
    check("c17_v3", v3(cm[17]), 50)
    check("c17_div_3p50_exact", cm[17] % (3 ** 50), 0)
    check("c17_u3", (cm[17] // (3 ** 50)) % 3, 2 if mutate == 1 else 1)
    check("c17_u9", (cm[17] // (3 ** 50)) % 9, 1)
    check("c17_u27", (cm[17] // (3 ** 50)) % 27, 1)
    check("c18_mod_D", cm[18], 0)
    check("c19_mod_D", cm[19], 0)
    check("c20_mod_D", cm[20], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    yg_rem_bad = sum(1 for k in range(N_SERIES) if ((y[k] - gamma[k]) % MOD_Y) % 27 != 0)
    check("y_minus_gamma_div_27_exact", yg_rem_bad, 0)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_hex = [0] * N_SERIES
    d_hept = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 18):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 16:
                d_hex[k] = (d_hex[k] + add) % MOD_D
            d_hept[k] = (d_hept[k] + add) % MOD_D

    mm_hept = [k for k in range(N_SERIES) if d_hept[k] != d_direct[k]]
    mm_hex = [k for k in range(N_SERIES) if d_hex[k] != d_direct[k]]
    check("heptadecic_mismatches", len(mm_hept), 0)
    check("hexadecic_only_mismatches", len(mm_hex), 44 if mutate == 2 else 45)
    check("hexadecic_only_first", mm_hex[0], 34)
    check("mm_hex_split", (sum(k % 3 == 0 for k in mm_hex), sum(k % 3 == 1 for k in mm_hex), sum(k % 3 == 2 for k in mm_hex)), (14, 17, 14))

    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_17 = poly_pow_dict(Q3, 17, 3)
    terms3 = sorted((k, v) for k, v in Q3_17.items() if k < N_SERIES)
    expected_Q3_17 = [
        (34, 1), (35, 1), (36, 2), (38, 2), (39, 2), (40, 1), (42, 1), (43, 2), (45, 2),
        (46, 2), (47, 1), (49, 1), (50, 1), (51, 2), (52, 2), (53, 1), (55, 1), (56, 1),
        (57, 2), (59, 2), (60, 2), (62, 2), (63, 2), (64, 1), (66, 1), (67, 1), (68, 2),
    ]
    check("Q3_17_terms", terms3, expected_Q3_17)
    check("Q3_17_count", len(terms3), 27)
    check("Q3_17_max_shift", max(k for k, _ in terms3), 68)
    check("Q3_17_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (9, 9, 9))

    # Block size B = 3^12: exact quadratic shift mod 3^56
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
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK
    PB_direct = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        PB_direct = (PB_direct * (B + j)) % MOD_CHK
    check("B12_P0_mod_3p54", P0 % MOD_Y, 20636373212924089573429577)
    check("B12_BS1_mod_3p54", (B * S1) % MOD_Y, 28315604307261461551177968)
    check("B12_B2e2_mod_3p54", (B * B * e2) % MOD_Y, 28315604307261461551177968)
    check("B12_BS1_minus_B2e2_mod_3p56", (B * S1 - B * B * e2) % MOD_CHK, 1 if mutate == 3 else 0)
    check("B12_PB_direct_vs_quad_mod_3p56", PB_direct, PB_quad)

    def u3_fact_mod_shifted(n, mod):
        res = 1
        p0_m = P0 % mod
        bs1_m = (B * S1) % mod
        b2e2_m = (B * B * e2) % mod
        while n > 0:
            qb, rem = divmod(n, B)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            if rem > 0:
                base = qb * B
                for j in range(1, rem + 1):
                    if j % 3 != 0:
                        res = (res * (base + j)) % mod
            n //= 3
        return res

    def comb_window_mod(lo, hi, mod):
        def u3_and_v3(n):
            v = 0
            t = n // 3
            while t > 0:
                v += t
                t //= 3
            return v, u3_fact_mod_shifted(n, mod)

        vn, un = u3_and_v3(2 * lo)
        vd, ud = u3_and_v3(lo)
        out = {}
        for x in range(lo, hi + 1):
            val = vn - 2 * vd
            if val < 62:
                u = (un * pow((ud * ud) % mod, -1, mod)) % mod
                out[x] = (u * pow(3, val, mod)) % mod
            else:
                out[x] = 0
            if x < hi:
                for t in (2 * x + 1, 2 * x + 2):
                    w = t
                    while w % 3 == 0:
                        vn += 1
                        w //= 3
                    un = (un * w) % mod
                w = x + 1
                while w % 3 == 0:
                    vd += 1
                    w //= 3
                ud = (ud * w) % mod
        return out

    q_polys = {}
    max_shift = 0
    for m in range(1, 18):
        vv = v3(cm[m])
        m_sub = 3 ** (51 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 55) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 68)

    fast_div_bad = 0

    def eval_yk_fast(k):
        nonlocal fast_div_bad
        lo = k - max_shift
        d0 = 2 * k - 1
        vd0 = v3(d0)
        extra = max(3, vd0)
        mod_w = MOD_Y * (3 ** extra)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        if cw[k] % (3 ** vd0) != 0:
            fast_div_bad += 1
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 18):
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
                c_hi = cw[x] % m_hi
                prod_num = 1
                for j in range(1, r + 1):
                    prod_num = (prod_num * (2 * x + 2 * j - 1)) % m_hi
                total = (c_hi * prod_num) % m_hi
                if total % (3 ** vden) != 0:
                    fast_div_bad += 1
                total = ((total // (3 ** vden)) * inv_den_u) % m_sub
                if x % 2 == 1:
                    total = (-total) % m_sub
                gx = (total * pow(8, -x, m_sub)) % m_sub
                tm = (tm + coeff * gx) % m_sub
            dk = (dk + cm[m] * tm) % MOD_D
        return (yk + 27 * dk) % MOD_Y

    for kt in (70, 85, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 38677163379645471958477998)
    check("y_367", eval_yk_fast(367), 49360394387240155429661889)
    check("y_368", eval_yk_fast(368), 16729827001568492213799054)

    expected_tower = {
        31: (51395521641930064781137017, 20247218005862441485110987),
        32: (20262646083329984727759456, 55557819988492794925447377),
        33: (55511535756090165197501970, 7775751043641794294828376),
        34: (7914603740849683478664597, 34822483872114676805905041),
        35: (34405925780491009254396378, 11832022389736088963065215),
        36: (13081696664607091617591204, 22653669833831792801194524),
        37: (18904647009218784837616557, 48338464504584740977196766),
        38: (1435795975383705177540498, 29433817495365956139580209),
        39: (53842349076888944157768675, 27998021519982250962039711),
        40: (12922163778453346597864482, 32305409446133366494661205),
        41: (19383245667680019896796723, 19383245667680019896796723),
        42: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    check("fast_eval_exact_divisibility", fast_div_bad, 0)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
