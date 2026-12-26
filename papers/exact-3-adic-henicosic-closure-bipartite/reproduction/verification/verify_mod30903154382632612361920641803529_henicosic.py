#!/usr/bin/env python3
"""Read-only exact verifier for MOD30903154382632612361920641803529-HENICOSIC (3^66).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.

CLI options:
  (none)          Run full verification suite (including B=3^14 block & tower checks).
  --core          Run fast core suite only (skips the B=3^14 shifted-factorial tower loop).
  --mutate N      Inject single-mutation negative control N in {1, 2, 3} (core suite, exit 1):
                    1: perturb c21_u9 expectation (6 instead of 7)
                    2: perturb icosic_only_mismatches expectation (65 instead of 66)
                    3: perturb Q9_21_unit_split count expectation (14 instead of 15)
  --negative [N]  Alias for --mutate N (default N=1 when omitted).
  Any other flag  Print usage error to stderr and exit 2.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 66          # 30,903,154,382,632,612,361,920,641,803,529
MOD_D = 3 ** 63          # 1,144,561,273,430,837,494,885,949,696,427
MOD_PREV = 3 ** 65       # 10,301,051,460,877,537,453,973,547,267,843
MOD_CHK = 3 ** 69        # 834,385,168,331,080,533,771,857,328,695,283
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 14              # 4,782,969 (block parameters verified mod 3^66 and BS1=B^2e2 mod 3^69)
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
        return None, False
    if len(argv) == 1 and argv[0] == "--core":
        return None, True
    if len(argv) == 1 and argv[0] == "--negative":
        return 1, True
    if len(argv) == 2 and argv[0] in ("--mutate", "--negative") and argv[1] in ("1", "2", "3"):
        return int(argv[1]), True
    sys.stderr.write("Usage: verify_mod30903154382632612361920641803529_henicosic.py [--core | --mutate {1,2,3} | --negative [{1,2,3}]]\n")
    sys.exit(2)


def main(argv=None):
    mutate, core_only = parse_args(sys.argv[1:] if argv is None else argv)

    check("MOD_Y", MOD_Y, 30903154382632612361920641803529)
    check("MOD_D", MOD_D, 1144561273430837494885949696427)
    check("MOD_PREV", MOD_PREV, 10301051460877537453973547267843)
    check("MOD_CHK", MOD_CHK, 834385168331080533771857328695283)

    S, (c0, c1, c2, c3, p0, r0, P, R, rho) = hensel_S_mod(N_SERIES, MOD_Y)
    f_c3 = [(p0[k] - P[k]) % MOD_Y for k in range(N_SERIES + 1)]
    f_c2 = [(R[k] + r0[k] - poly_mul(p0, P, N_SERIES, MOD_Y)[k]) % MOD_Y for k in range(N_SERIES + 1)]
    f_c1 = [(poly_mul(p0, R, N_SERIES, MOD_Y)[k] - poly_mul(r0, P, N_SERIES, MOD_Y)[k]) % MOD_Y for k in range(N_SERIES + 1)]
    f_c0 = poly_mul(r0, R, N_SERIES, MOD_Y)
    check("quartic_factorization_mod_3p66", (f_c3 == c3 and f_c2 == c2 and f_c1 == c1 and f_c0 == c0), True)
    check("rho_sq_eq_R_mod_3p66", poly_mul(rho, rho, N_SERIES, MOD_Y) == R, True)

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
        61: 27639035195440964691319970447052,
        62: 24671654116175830445319360122982,
        63: 6104326791631133306058398380944,
        64: 13734735281170049938631396357124,
        65: 27469470562340099877262792714248,
        66: 20602102921755074907947094535686,
        67: 0,
        68: 0,
    }
    expected_q = {
        61: 511833985100758605394814267538,
        62: 456882483632885748987395557833,
        63: 113043088733909876038118488536,
        64: 254346949651297221085766599206,
        65: 508693899302594442171533198412,
        66: 381520424476945831628649898809,
        67: 0,
        68: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 25):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c20_mod_D", cm[20], 122463346128402365707961695914)
    check("c21_mod_D", cm[21], 890214323779540273800183097221)
    check("v3_C20", v3(catalan(20)), 1)
    check("v3_C21", v3(catalan(21)), 1)
    check("c21_v3", v3(cm[21]), 61)
    check("c21_div_3p61_exact", cm[21] % (3 ** 61), 0)
    check("c21_u3", (cm[21] // (3 ** 61)) % 3, 1)
    check("c21_u9", (cm[21] // (3 ** 61)) % 9, 6 if mutate == 1 else 7)
    check("c22_mod_D", cm[22], 0)
    check("c23_mod_D", cm[23], 0)
    check("c24_mod_D", cm[24], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    yg_rem_bad = sum(1 for k in range(N_SERIES) if ((y[k] - gamma[k]) % MOD_Y) % 27 != 0)
    check("y_minus_gamma_div_27_exact", yg_rem_bad, 0)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_ico = [0] * N_SERIES
    d_hen = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 22):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 20:
                d_ico[k] = (d_ico[k] + add) % MOD_D
            d_hen[k] = (d_hen[k] + add) % MOD_D

    mm_hen = [k for k in range(N_SERIES) if d_hen[k] != d_direct[k]]
    mm_ico = [k for k in range(N_SERIES) if d_ico[k] != d_direct[k]]
    check("henicosic_mismatches", len(mm_hen), 0)
    check("icosic_only_mismatches", len(mm_ico), 65 if mutate == 2 else 66)
    check("icosic_only_first", mm_ico[0], 42)
    check("icosic_only_last", mm_ico[-1], 119)
    check("mm_ico_split", (sum(k % 3 == 0 for k in mm_ico), sum(k % 3 == 1 for k in mm_ico), sum(k % 3 == 2 for k in mm_ico)), (22, 22, 22))
    sub61 = [k for k in mm_ico if v3((d_direct[k] - d_ico[k]) % MOD_D) == 61]
    sub62 = [k for k in mm_ico if v3((d_direct[k] - d_ico[k]) % MOD_D) == 62]
    check("mm_ico_v61", (len(sub61), (sum(k % 3 == 0 for k in sub61), sum(k % 3 == 1 for k in sub61), sum(k % 3 == 2 for k in sub61))), (54, (18, 18, 18)))
    check("mm_ico_v62", (len(sub62), (sum(k % 3 == 0 for k in sub62), sum(k % 3 == 1 for k in sub62), sum(k % 3 == 2 for k in sub62))), (12, (4, 4, 4)))

    # Mod-9 support of Q_9(sigma)^21
    Q9 = {k: q[k] % 9 for k in range(2, N_SERIES) if q[k] % 9 != 0}
    check("Q9_terms", sorted(Q9.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_21 = poly_pow_dict(Q9, 21, 9)
    terms9 = sorted((k, v) for k, v in Q9_21.items() if k < N_SERIES)
    expected_Q9_21 = [
        (42, 1), (43, 6), (45, 8), (47, 6), (48, 5), (51, 7), (52, 6), (54, 2),
        (56, 6), (57, 5), (60, 5), (61, 3), (63, 1), (65, 3), (66, 4), (69, 5),
        (70, 3), (72, 7), (74, 3), (75, 7), (78, 4), (79, 6), (81, 8), (83, 6),
        (84, 8),
    ]
    check("Q9_21_terms", terms9, expected_Q9_21)
    check("Q9_21_count", len(terms9), 25)
    check("Q9_21_split", (sum(k % 3 == 0 for k, _ in terms9), sum(k % 3 == 1 for k, _ in terms9), sum(k % 3 == 2 for k, _ in terms9)), (15, 5, 5))
    u0 = [(k, v) for k, v in terms9 if v % 3 != 0]
    u1 = [(k, v) for k, v in terms9 if v % 3 == 0]
    check("Q9_21_unit_split", (len(u0), (sum(k % 3 == 0 for k, _ in u0), sum(k % 3 == 1 for k, _ in u0), sum(k % 3 == 2 for k, _ in u0))), (14 if mutate == 3 else 15, (15, 0, 0)))
    check("Q9_21_mult3_split", (len(u1), (sum(k % 3 == 0 for k, _ in u1), sum(k % 3 == 1 for k, _ in u1), sum(k % 3 == 2 for k, _ in u1))), (10, (0, 5, 5)))

    if core_only:
        print(f"passed={PASSED} failed={FAILED} mode=core")
        sys.exit(0 if FAILED == 0 else 1)

    # Block size B = 3^14 stability mod 3^69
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
    check("B14_P0_mod_3p66", P0 % MOD_Y, 15477313703457646570926834189323)
    check("B14_BS1_mod_3p66", (B * S1) % MOD_Y, 20453180364194203699360725541554)
    check("B14_B2e2_mod_3p66", (B * B * e2) % MOD_Y, 20453180364194203699360725541554)
    check("B14_BS1_minus_B2e2_mod_3p69", (B * S1 - B * B * e2) % MOD_CHK, 0)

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
                for j in range(1, rem + 1):
                    if j % 3 != 0:
                        res = (res * (qb * B + j)) % mod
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
    for m in range(1, 22):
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

    fast_div_bad = 0

    def eval_yk_fast(k):
        nonlocal fast_div_bad
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        if cw[k] % (3 ** vd0) != 0:
            fast_div_bad += 1
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 22):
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

    check("y_366", eval_yk_fast(366), 23972442205877653373014376818755)
    check("y_367", eval_yk_fast(367), 10923651905626471573174294079046)
    check("y_368", eval_yk_fast(368), 5501214449262603375441885347130)

    expected_tower = {
        51: (28614031835770937372148742410675, 14879296554600887433517346053551),
        52: (6867367640585024969315698178562, 17168419101462562423289245446405),
        53: (10301051460877537453973547267843, 10301051460877537453973547267843),
        54: (0, 0),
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
