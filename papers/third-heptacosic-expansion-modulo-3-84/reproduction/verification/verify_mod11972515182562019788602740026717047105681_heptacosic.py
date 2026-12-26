"""Pure-integer and Fraction verifier for the heptacosic expansion modulo 3^84.

Checks the 3Z-sublattice lifting of Q_27(sigma)^27 mod 27 (17/55 on [54,108]),
complete 56/56 full support of Q_81(sigma)^26 mod 81 (closing {81,85} at 54 = 2*3^3),
boundary terms T_k and q_k for 74 <= k <= 85, the B = 3^17 block engine
(last zero-defect modulus: defect mod 3^84 = 0, defect mod 3^85 = defect mod 3^86 = 2*3^84),
the base block m = 122 (d_83 = (2, 2, 2)), and the twin repunit tower
for 63 <= m <= 72 modulo 3^84.

Read-only, standard library only, deterministic under -I -B and -I -B -O.
Supports strict CLI modes: (none), --mutate {1,2,3}, --negative (invalid args exit 2).
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 84
MOD_D = 3 ** 81
MOD_PREV = 3 ** 83
MOD_CHK = 3 ** 85
MOD_CHK2 = 3 ** 86
B_17 = 3 ** 17
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)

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
    """Exact division-free 3-adic polynomial shift-lifting for B_k = 3^k."""
    d = (89 // r_start) + 1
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


def eval_poly(poly, x, mod):
    res = 0
    for c in reversed(poly):
        res = (res * x + c) % mod
    return res


def parse_args(argv):
    if not argv:
        return None, False
    if argv == ["--negative"]:
        return None, True
    if len(argv) == 2 and argv[0] == "--mutate" and argv[1] in ("1", "2", "3"):
        return int(argv[1]), False
    sys.stderr.write("Usage: verify_mod...py [--mutate {1,2,3} | --negative]\n")
    sys.exit(2)


def main():
    global PASSED, FAILED
    PASSED = 0
    FAILED = 0
    mutate, negative = parse_args(sys.argv[1:])
    check("MOD_Y", MOD_Y, 11972515182562019788602740026717047105681)
    check("MOD_D", MOD_D, 443426488243037769948249630619149892803)
    check("MOD_PREV", MOD_PREV, 3990838394187339929534246675572349035227)
    check("MOD_CHK", MOD_CHK, 35917545547686059365808220080151141317043)
    check("MOD_CHK2", MOD_CHK2, 107752636643058178097424660240453423951129)
    check("B_17", B_17, 129140163)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D
    check("T_div_27_all_k_2_to_119", all(T[k] % 27 == 0 for k in range(2, N_SERIES)), True)
    check("S82_v3", v3(S[82]), 3)
    check("S85_v3", v3(S[85]), 0)

    cm = {}
    for m in range(1, 29):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c25_mod_3p81", cm[25], 236413024824591696277850511797864094654)
    check("c25_v3", v3(cm[25]), 74)
    check("c25_u27", (cm[25] // (3 ** 74)) % 27, 5)
    check("c26_mod_3p81", cm[26], 10948802178840438764154311867139503526)
    check("c26_v3", v3(cm[26]), 77)
    check("c26_u9", (cm[26] // (3 ** 77)) % 9, 2)
    check("c26_u27", (cm[26] // (3 ** 77)) % 27, 2)
    c27_val = cm[27] + (1 if mutate == 1 else 0)
    check("c27_mod_3p81", c27_val % MOD_D, 328464065365213162924629356014185105780)
    check("c27_v3", v3(cm[27]), 78)
    check("c27_u27", (cm[27] // (3 ** 78)) % 27, 20)
    check("c28_vanishes_mod_3p81", cm[28], 0)

    Q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        Q[k] = q[k]
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        A[k] = (54 * Q[k]) % MOD_Y
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    rem27 = sum(((y[k] - gamma[k]) % MOD_Y) % 27 for k in range(N_SERIES + 1))
    check("diff_divisible_by_27", rem27, 0)
    d_exact = [((y[k] - gamma[k]) % MOD_Y) // 27 for k in range(N_SERIES + 1)]

    d_27 = [0] * (N_SERIES + 1)
    d_26 = [0] * (N_SERIES + 1)
    d_25 = [0] * (N_SERIES + 1)
    Q_pow = [0] * (N_SERIES + 1)
    Q_pow[0] = 1
    for m in range(1, 28):
        Q_pow = poly_mul(Q_pow, Q, N_SERIES, MOD_D)
        g_pow = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        term_poly = poly_mul(Q_pow, g_pow, N_SERIES, MOD_D)
        for k in range(N_SERIES + 1):
            inc = (cm[m] * term_poly[k]) % MOD_D
            d_27[k] = (d_27[k] + inc) % MOD_D
            if m <= 26:
                d_26[k] = (d_26[k] + inc) % MOD_D
            if m <= 25:
                d_25[k] = (d_25[k] + inc) % MOD_D

    mm_27 = [k for k in range(N_SERIES) if (d_exact[k] - d_27[k]) % MOD_D != 0]
    mm_26 = [k for k in range(N_SERIES) if (d_exact[k] - d_26[k]) % MOD_D != 0]
    mm_25 = [k for k in range(N_SERIES) if (d_exact[k] - d_25[k]) % MOD_D != 0]
    check("heptacosic_mm_count", len(mm_27), 0)
    check("hexacosic_mm_count", len(mm_26), 63)
    check("hexacosic_mm_min", mm_26[0], 54)
    check("hexacosic_mm_max", mm_26[-1], 119)
    check("hexacosic_mm_split", tuple(sum(1 for k in mm_26 if k % 3 == r) for r in range(3)), (21, 21, 21))
    mm_26_v = [v3((d_exact[k] - d_26[k]) % MOD_D) for k in mm_26]
    check("hexacosic_mm_v_dist", tuple(mm_26_v.count(x) for x in (78, 79, 80)), (33, 21, 9))
    check("pentacosic_mm_count", len(mm_25), 68)
    check("pentacosic_mm_min", mm_25[0], 52)
    check("pentacosic_mm_max", mm_25[-1], 119)
    check("pentacosic_mm_split", tuple(sum(1 for k in mm_25 if k % 3 == r) for r in range(3)), (22, 23, 23))
    mm_25_v = [v3((d_exact[k] - d_25[k]) % MOD_D) for k in mm_25]
    check("pentacosic_mm_v_dist", tuple(mm_25_v.count(x) for x in (77, 78, 79, 80)), (50, 12, 3, 3))

    Q27_dict = {k: q[k] % 27 for k in range(2, 10) if q[k] % 27 != 0}
    Q27_27 = poly_pow_dict(Q27_dict, 27, 27)
    ks27 = sorted(Q27_27.keys())
    span27 = list(range(ks27[0], ks27[-1] + 1))
    gaps27 = [k for k in span27 if k not in Q27_27]
    check("Q27_27_span_len", len(span27), 55)
    Q9_dict = {k: q[k] % 9 for k in range(2, 10) if q[k] % 9 != 0}
    Q9_27 = poly_pow_dict(Q9_dict, 27, 9)
    check("Q9_27_support_len", len(Q9_27), 5)
    check("Q9_27_vals", sorted(Q9_27.items()), [(54, 1), (63, 6), (81, 5), (99, 6), (108, 8)])
    q27_support_len = len(ks27) - (1 if mutate == 2 else 0)
    check("Q27_27_support_len", q27_support_len, 17)
    check("Q27_27_split_mod3", tuple(sum(1 for k in ks27 if k % 3 == r) for r in range(3)), (17, 0, 0))
    check("Q27_27_gaps_count", len(gaps27), 38)
    v01_27 = [(k, v) for k, v in sorted(Q27_27.items()) if v3(v) <= 1]
    v2_27 = [(k, v) for k, v in sorted(Q27_27.items()) if v3(v) == 2]
    check("Q27_27_v01", v01_27, [(54, 1), (63, 15), (81, 14), (99, 15), (108, 26)])
    check("Q27_27_v2", v2_27, [(57, 18), (66, 18), (69, 18), (72, 18), (75, 9), (78, 18), (84, 9), (87, 9), (90, 9), (93, 18), (96, 9), (105, 18)])

    Q81_dict = {k: q[k] % 81 for k in range(2, 10) if q[k] % 81 != 0}
    Q81_26 = poly_pow_dict(Q81_dict, 26, 81)
    ks81 = sorted(Q81_26.keys())
    span81 = list(range(ks81[0], ks81[-1] + 1))
    gaps81 = [k for k in span81 if k not in Q81_26]
    check("Q81_26_span_len", len(span81), 56)
    check("Q81_26_full_support", len(ks81), 56)
    check("Q81_26_gaps", gaps81, [])
    check("Q81_26_split_mod3", tuple(sum(1 for k in ks81 if k % 3 == r) for r in range(3)), (18, 19, 19))
    q81_v_dist = tuple(sum(1 for val in Q81_26.values() if v3(val) == r) for r in range(4))
    check("Q81_26_v_dist", q81_v_dist, (41, 9, 3, 3))
    v3_81 = [(k, v) for k, v in sorted(Q81_26.items()) if v3(v) == 3]
    check("Q81_26_v3_items", v3_81, [(81, 54), (85, 54), (107, 54)])
    if negative:
        check("negative_Q81_26_nonzero_gaps", len(gaps81) > 0, True)

    # Next-level preview: Q_81(sigma)^27 mod 81
    Q81_27 = poly_pow_dict(Q81_dict, 27, 81)
    ks81_27 = sorted(Q81_27.keys())
    gaps81_27 = [k for k in range(54, 109) if k not in Q81_27]
    q81_27_v_dist = tuple(sum(1 for val in Q81_27.values() if v3(val) == r) for r in range(4))
    check("Q81_27_preview_len", len(ks81_27), 43)
    check("Q81_27_preview_range", (ks81_27[0], ks81_27[-1]), (54, 108))
    check("Q81_27_preview_v_dist", q81_27_v_dist, (3, 2, 12, 26))
    check("Q81_27_preview_gaps", gaps81_27, [56, 60, 64, 68, 76, 80, 82, 86, 94, 98, 102, 106])

    expected_boundary = {
        74: (9064662011298995851394472939780768468606, 167864111320351775025823572958903119789),
        75: (9935024199318175915621505212774734681, 221897226051135888231821509850552256303),
        76: (7476207087784879602790035953278424324337, 360161523524942581322088444073990211667),
        77: (8297367251197912510101609343313887088787, 375368193217776524050080543889461744342),
        78: (9235314637851910097564162059932171224181, 392737589266924627521609297900911450553),
        79: (2939753385018657808175432736326956696731, 276153121621864399940336532648963033378),
        80: (6651397323645566549223744459287248392045, 344887268633473821070860823814894361069),
        81: (3990838394187339929534246675572349035227, 295617658828691846632166420412766595202),
        82: (0, 0),
        83: (10642235717832906478757991134859597427272, 197078439219127897754777613608511063468),
        84: (7981676788374679859068493351144698070454, 147808829414345923316083210206383297601),
        85: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(7, 17, MOD_CHK2)
    B17, P0_17, F_17 = levels[17]
    BS1_17 = (B17 * F_17[1]) % MOD_CHK2
    B2e2_17 = (B17 * B17 * F_17[2]) % MOD_CHK2
    check("B17_P0_mod_3p84", P0_17 % MOD_Y, 825590502103108993334281280035263712643)
    check("B17_BS1_mod_3p84", BS1_17 % MOD_Y, 468159739700680512824451507484738752465)
    check("B17_B2e2_mod_3p84", B2e2_17 % MOD_Y, 468159739700680512824451507484738752465)
    check("B17_defect_mod_3p84", (BS1_17 - B2e2_17) % MOD_Y, 0)
    check("B17_defect_mod_3p85", ((BS1_17 - B2e2_17) + (1 if mutate == 3 else 0)) % MOD_CHK, 23945030365124039577205480053434094211362)
    check("B17_defect_mod_3p86", (BS1_17 - B2e2_17) % MOD_CHK2, 23945030365124039577205480053434094211362)

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0_17 % mod
        bs1_m = BS1_17 % mod
        b2e2_m = B2e2_17 % mod
        while n > 0:
            qb, rem = divmod(n, B_17)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B_17) % mod
            for r in range(16, 6, -1):
                Br, P0r, Fr = levels[r]
                cnt, rem = divmod(rem, Br)
                for _ in range(cnt):
                    res = (res * (P0r % mod) * eval_poly(Fr, offset, mod)) % mod
                    offset = (offset + Br) % mod
            for j in range(1, rem + 1):
                if j % 3 != 0:
                    res = (res * (offset + j)) % mod
            n //= 3
        return res

    def v3_fact(n):
        c = 0
        while n > 0:
            n //= 3
            c += n
        return c

    def comb_window_mod(lo, hi, mod_w):
        u_2lo = u3_fact_fast(2 * lo, mod_w)
        u_lo = u3_fact_fast(lo, mod_w)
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
    for m in range(1, 28):
        vm = v3(cm[m])
        m_sub = MOD_D // (3 ** vm)
        qm = {k: q[k] % m_sub for k in range(2, N_SERIES) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qm, m, m_sub)
        qp = {k: v for k, v in qp.items() if k < N_SERIES and v != 0}
        q_polys[m] = (m_sub, qp)
        if qp and max(qp.keys()) > max_shift:
            max_shift = max(qp.keys())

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
        for m in range(1, 28):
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

    for kt in (76, 99, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    prev_base = {
        366: 2317368360682264682812796861911320967191,
        367: 3310337595442728413662685366515675409745,
        368: 586764285685673238803025899731925765343,
    }
    curr_base = {
        366: 10299045149056944541881290213056019037645,
        367: 11292014383817408272731178717660373480199,
        368: 8568441074060353097871519250876623835797,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        63: (11429332941133991354358862221308403958530, 1600958185261557490403008268572842960024),
        64: (1629546724284085302731633416225929441453, 7169640626777347317393715220998518225609),
        65: (7083875009709763880407839778039258781322, 2436108484791997625024334390438539534535),
        66: (2693405335994747935981960719316317867396, 4664189728186026913529736855401428502076),
        67: (3892299174577775980656857868768093503493, 9952461180565958836616269487229808705134),
        68: (295617658828691846632166420412766595202, 6060162005988182855959411618461715201641),
        69: (11085662206075944248706240765478747320075, 5764544347159491009327245198048948606439),
        70: (2660558929458226619689497783714899356818, 6651397323645566549223744459287248392045),
        71: (3990838394187339929534246675572349035227, 3990838394187339929534246675572349035227),
        72: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
